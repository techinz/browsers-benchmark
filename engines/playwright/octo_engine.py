import asyncio
import json
import os
from typing import Dict, Optional
from urllib.error import HTTPError
from urllib.request import Request, urlopen

import psutil
from patchright.async_api import async_playwright

from config.settings import settings
from engines.playwright_base import PlaywrightBase
from utils.js_script import load_js_script
from utils.process import find_new_child_processes


class OctoEngine(PlaywrightBase):
    def __init__(
            self,
            name: str = "octo_browser",
            local_api_url: str = "http://localhost:58888",
            headless: bool = False,
            proxy: Optional[Dict[str, str]] = None,
            **kwargs
    ):
        """
        Initialize the OctoEngine with the given parameters

        Every start launches a one-time Windows profile (languages, timezone, geolocation and WebRTC from the
        proxy's IP) through the Local API of the running Octo Browser app. Octo deletes one-time profiles when
        they stop. Requires a plan with API access.

        :param name: Name of the engine instance
        :param local_api_url: Local API of the running Octo Browser app
        :param headless: Whether to run the browser in headless mode
        :param proxy: Proxy settings, if any
        """

        super().__init__(name, "chromium", None, headless, proxy)
        self._local_api_url = local_api_url.rstrip("/")
        self._profile_id: Optional[str] = None

    @property
    def supported_proxy_protocols(self) -> list[str]:
        return ["http", "socks5"]

    def _call(self, path: str, body: dict) -> dict:
        """POST to the Octo Browser Local API"""

        req = Request(self._local_api_url + path, data=json.dumps(body).encode("utf-8"), method="POST",
                      headers={"Content-Type": "application/json"})
        try:
            with urlopen(req, timeout=180) as resp:
                return json.loads(resp.read() or b"{}")
        except HTTPError as e:
            raise RuntimeError(f"Octo Browser API {path} failed: {e.code} {e.read()[:300]!r}")

    def _start_profile(self) -> str:
        """Start a one-time profile and return its CDP URL"""

        profile_data: dict = {
            "fingerprint": {
                "os": "win",
                "languages": {"type": "ip"},
                "timezone": {"type": "ip"},
                "geolocation": {"type": "ip"},
                "webrtc": {"type": "ip"},
            },
        }
        if self.proxy:
            profile_data["proxy"] = {
                "type": self.proxy["protocol"],
                "host": self.proxy["host"],
                "port": int(self.proxy["port"]),
                "login": self.proxy.get("username", ""),
                "password": self.proxy.get("password", ""),
            }

        started = self._call("/api/profiles/one_time/start", {
            "profile_data": profile_data,
            "headless": self.headless,
            "debug_port": True,
            "timeout": 120,
        })
        if not started.get("ws_endpoint"):
            raise RuntimeError(f"Octo Browser failed to launch the profile: {started}")
        self._profile_id = started["uuid"]
        return started["ws_endpoint"]

    async def start(self) -> None:
        """Launch a one-time Octo Browser profile and connect via CDP"""

        self._start_time = asyncio.get_event_loop().time()

        parent_process = psutil.Process(os.getpid())
        process_children_before = parent_process.children(recursive=True)

        ws_endpoint = await asyncio.to_thread(self._start_profile)

        self.playwright = await async_playwright().start()
        self.browser = await self.playwright.chromium.connect_over_cdp(ws_endpoint)
        self.context = self.browser.contexts[0]

        await self.context.add_init_script(await load_js_script('unlockShadowDom.js'))

        self.page = await self.context.new_page()
        self.page.set_default_timeout(settings.browser.action_timeout_s * 1000)
        self.page.set_default_navigation_timeout(settings.browser.page_load_timeout_s * 1000)

        process_children_after = parent_process.children(recursive=True)
        self.process_list = find_new_child_processes(process_children_before, process_children_after)

    async def stop(self) -> None:
        """Close the page, disconnect and stop the profile (Octo deletes one-time profiles on stop)"""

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

        if self._profile_id:
            try:
                await asyncio.to_thread(self._call, "/api/profiles/stop", {"uuid": self._profile_id})
            except:
                try:
                    await asyncio.to_thread(self._call, "/api/profiles/force_stop", {"uuid": self._profile_id})
                except:
                    pass
            self._profile_id = None

        self.process_list = None
