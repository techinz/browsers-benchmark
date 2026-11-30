import asyncio
import os
import secrets
import shutil
import string
import tempfile
from typing import Dict, Optional

import psutil
from patchright.async_api import async_playwright

from config.settings import settings
from engines.playwright_base import PlaywrightBase
from utils.js_script import load_js_script
from utils.process import find_new_child_processes
from utils.real_ip import get_real_ip

# the SDK reports its exceptions (with profile and proxy data) to GoLogin's Sentry unless this is set
os.environ.setdefault("DISABLE_TELEMETRY", "true")

from gologin import GoLogin  # noqa: E402


class GoLoginEngine(PlaywrightBase):
    def __init__(
            self,
            name: str = "gologin",
            api_token: str = "",
            headless: bool = False,
            proxy: Optional[Dict[str, str]] = None,
            **kwargs
    ):
        """
        Initialize the GoLoginEngine with the given parameters

        Every start creates a fresh Linux profile (the OS it really runs on; timezone, geolocation and language from the
        proxy's IP, WebRTC showing the proxy's IP), runs it locally in GoLogin's Orbita browser and deletes the profile
        on stop.

        :param name: Name of the engine instance
        :param api_token: GoLogin API token
        :param headless: Whether to run the browser in headless mode
        :param proxy: Proxy settings, if any
        """

        super().__init__(name, "chromium", None, headless, proxy)
        self._api_token = api_token
        self._gologin: Optional[GoLogin] = None
        self._profile_id: Optional[str] = None
        self._tmpdir: Optional[str] = None

    @property
    def supported_proxy_protocols(self) -> list[str]:
        return ["http", "socks5"]

    def _create_profile(self) -> str:
        """Create a fresh profile for this run and return its ID"""

        suffix = "".join(secrets.choice(string.ascii_lowercase + string.digits) for _ in range(6))
        profile: dict = {
            "name": f"benchmark-{self.name}-{suffix}",
            "os": "lin",
            "autoLang": True,
            "timezone": {"enabled": True, "fillBasedOnIp": True},
            "geolocation": {"mode": "prompt", "enabled": True, "fillBasedOnIp": True},
            "webRTC": {"mode": "alerted", "enabled": True},
        }
        if self.proxy:
            profile["proxy"] = {
                "mode": self.proxy["protocol"],
                "host": self.proxy["host"],
                "port": int(self.proxy["port"]),
                "username": self.proxy.get("username", ""),
                "password": self.proxy.get("password", ""),
            }
        return self._gologin.createProfileWithCustomParams(profile)

    def _launch(self) -> str:
        """Create the profile and launch it in Orbita, return the debugger address"""

        self._tmpdir = tempfile.mkdtemp(prefix="gologin-")
        self._gologin = GoLogin({
            "token": self._api_token,
            "tmpdir": self._tmpdir,
            "local": True,  # the profile is deleted after the run, so it is never uploaded back
            "writeCookiesFromServer": False,
            "restore_last_session": False,
            "extra_params": ["--headless=new"] if self.headless else [],
        })
        self._profile_id = self._create_profile()
        self._gologin.setProfileId(self._profile_id)
        address = self._gologin.start()

        # the profile's timezone and geolocation come from a lookup through the proxy
        if self.proxy and self._gologin.tz.get("ip") in (None, get_real_ip()):
            raise RuntimeError("GoLogin could not resolve the proxy's location")
        return address

    async def start(self) -> None:
        """Create a GoLogin profile, launch it in Orbita and connect via CDP"""

        self._start_time = asyncio.get_event_loop().time()

        parent_process = psutil.Process(os.getpid())
        process_children_before = parent_process.children(recursive=True)

        address = await asyncio.to_thread(self._launch)

        self.playwright = await async_playwright().start()
        self.browser = await self.playwright.chromium.connect_over_cdp(f"http://{address}")
        self.context = self.browser.contexts[0]

        await self.context.add_init_script(await load_js_script('unlockShadowDom.js'))

        self.page = await self.context.new_page()
        self.page.set_default_timeout(settings.browser.action_timeout_s * 1000)
        self.page.set_default_navigation_timeout(settings.browser.page_load_timeout_s * 1000)

        process_children_after = parent_process.children(recursive=True)
        self.process_list = find_new_child_processes(process_children_before, process_children_after)

    async def stop(self) -> None:
        """Close the page, disconnect, stop Orbita and delete the profile"""

        try:
            if self.page:
                await self.page.close()
        except:
            pass
        self.page = None

        try:
            if self.browser:
                await self.browser.close()
        except:
            pass
        self.browser = None
        self.context = None

        try:
            if self.playwright:
                await self.playwright.stop()
        except:
            pass
        self.playwright = None

        if self._gologin:
            try:
                await asyncio.to_thread(self._gologin.stop)
            except:
                pass
            if self._profile_id:
                try:
                    await asyncio.to_thread(self._gologin.delete, self._profile_id)
                except:
                    pass
            self._gologin = None
            self._profile_id = None

        if self._tmpdir:
            shutil.rmtree(self._tmpdir, ignore_errors=True)
            self._tmpdir = None

        self.process_list = None
