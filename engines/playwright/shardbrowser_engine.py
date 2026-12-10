import asyncio
import os
import shutil
import tempfile
from typing import Dict, Optional

import psutil
from patchright.async_api import async_playwright
from shardx import ShardX

from config.settings import settings
from engines.playwright_base import PlaywrightBase
from utils.js_script import load_js_script
from utils.process import find_new_child_processes
from utils.real_ip import get_real_ip


class ShardBrowserEngine(PlaywrightBase):
    def __init__(
            self,
            name: str = "shardbrowser",
            headless: bool = False,
            proxy: Optional[Dict[str, str]] = None,
            **kwargs
    ):
        """
        Initialize the ShardBrowserEngine with the given parameters

        Every start creates a fresh Linux profile (the OS it really runs on) from the bundled fingerprint library,
        with timezone, language and geolocation set to follow the proxy (the launcher's auto mode), and drops it on stop.

        :param name: Name of the engine instance
        :param headless: Whether to run the browser in headless mode
        :param proxy: Proxy settings, if any
        """

        super().__init__(name, "chromium", None, headless, proxy)
        self._profiles_dir: Optional[str] = None
        self._session = None

    @property
    def supported_proxy_protocols(self) -> list[str]:
        return ["http", "socks5"]

    def _proxy_url(self) -> Optional[str]:
        if not self.proxy:
            return None
        auth = ""
        if "username" in self.proxy and "password" in self.proxy:
            auth = f"{self.proxy['username']}:{self.proxy['password']}@"
        return f"{self.proxy['protocol']}://{auth}{self.proxy['host']}:{self.proxy['port']}"

    async def start(self) -> None:
        """Create a profile, launch the ShardBrowser engine and connect via CDP"""

        self._start_time = asyncio.get_event_loop().time()

        parent_process = psutil.Process(os.getpid())
        process_children_before = parent_process.children(recursive=True)

        self._profiles_dir = tempfile.mkdtemp(prefix="shardbrowser-")
        sdk = ShardX(profiles_dir=self._profiles_dir)
        profile = await asyncio.to_thread(sdk.create_profile, platform="Lin")

        # auto geolocation: timezone, language and coordinates follow the proxy's exit
        profile.config["timezone"] = "auto"
        profile.config.setdefault("navigator", {})["language"] = "auto"
        profile.config["geolocation"] = {**(profile.config.get("geolocation") or {}), "mode": "auto"}

        self._session = await asyncio.to_thread(
            sdk.launch, profile, proxy=self._proxy_url(), cdp=True, headless=self.headless,
            # without a GPU, ShardBrowser creates no WebGL context at all (headed or headless); let it fall back to SwiftShader
            extra_args=["--enable-unsafe-swiftshader"]
        )
        if not self._session.cdp_url:
            raise RuntimeError("ShardBrowser did not expose a CDP endpoint")

        # the SDK falls back to a direct lookup when the one through the proxy fails,
        # which would give the profile this machine's location instead of the proxy's
        geo = self._session.geo
        if self.proxy and (geo is None or geo.ip == get_real_ip()):
            raise RuntimeError("ShardBrowser could not resolve the proxy's location")

        self.playwright = await async_playwright().start()
        self.browser = await self.playwright.chromium.connect_over_cdp(self._session.cdp_url)
        self.context = self.browser.contexts[0]

        await self.context.add_init_script(await load_js_script('unlockShadowDom.js'))

        self.page = await self.context.new_page()
        self.page.set_default_timeout(settings.browser.action_timeout_s * 1000)
        self.page.set_default_navigation_timeout(settings.browser.page_load_timeout_s * 1000)

        process_children_after = parent_process.children(recursive=True)
        self.process_list = find_new_child_processes(process_children_before, process_children_after)

    async def stop(self) -> None:
        """Close the page, disconnect, stop the engine and delete the profile"""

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

        if self._session:
            await asyncio.to_thread(self._session.stop)
            self._session = None

        if self._profiles_dir:
            shutil.rmtree(self._profiles_dir, ignore_errors=True)
            self._profiles_dir = None

        self.process_list = None
