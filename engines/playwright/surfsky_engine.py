import asyncio
import json
from typing import Dict, Optional
from urllib.error import HTTPError
from urllib.request import Request, urlopen

from patchright.async_api import async_playwright

from config.settings import settings
from engines.playwright_base import PlaywrightBase
from utils.js_script import load_js_script


class SurfskyEngine(PlaywrightBase):
    def __init__(
            self,
            name: str = "surfsky",
            api_token: str = "",
            base_url: str = "",
            proxy: Optional[Dict[str, str]] = None,
            **kwargs
    ):
        """
        Initialize the SurfskyEngine with the given parameters

        Every start opens a one-time Windows profile in Surfsky's cloud (timezone, languages and geolocation
        derived from the proxy's IP) and stops it afterwards. The browser runs on Surfsky's machines, so there is
        no headless mode and no local memory or CPU usage to measure.

        :param name: Name of the engine instance
        :param api_token: Surfsky API token
        :param base_url: Surfsky API base URL of a region (from the Surfsky dashboard)
        :param proxy: Proxy settings, if any
        """

        super().__init__(name, "chromium", None, False, proxy)
        self._api_token = api_token
        self._base_url = base_url.rstrip("/")
        self._session_id: Optional[str] = None

    @property
    def supported_proxy_protocols(self) -> list[str]:
        return ["http", "socks5"]

    def _call(self, path: str, body: Optional[dict] = None) -> dict:
        """POST to the Surfsky API"""

        req = Request(self._base_url + path, data=json.dumps(body or {}).encode("utf-8"), method="POST",
                      headers={"Content-Type": "application/json", "X-Cloud-Api-Token": self._api_token,
                               # the API is behind Cloudflare, which refuses Python's default user agent
                               "User-Agent": "browsers-benchmark"})
        try:
            with urlopen(req, timeout=120) as resp:
                return json.loads(resp.read() or b"{}")
        except HTTPError as e:
            raise RuntimeError(f"Surfsky API {path} failed: {e.code} {e.read()[:300]!r}")

    def _start_session(self) -> str:
        """Start a one-time cloud browser and return its CDP URL"""

        body: dict = {
            "fingerprint": {"os": "win"},
            # the browser stops after this many seconds without CDP activity (the default is 30)
            "browser_settings": {"inactive_kill_timeout": 300},
        }
        if self.proxy:
            auth = ""
            if "username" in self.proxy and "password" in self.proxy:
                auth = f"{self.proxy['username']}:{self.proxy['password']}@"
            body["proxy"] = f"{self.proxy['protocol']}://{auth}{self.proxy['host']}:{self.proxy['port']}"

        session = self._call("/profiles/one_time", body)
        if not session.get("ws_url"):
            raise RuntimeError(f"Surfsky did not start a browser: {session}")
        self._session_id = session["internal_uuid"]
        return session["ws_url"]

    async def start(self) -> None:
        """Start a Surfsky cloud browser and connect via CDP"""

        self._start_time = asyncio.get_event_loop().time()

        ws_url = await asyncio.to_thread(self._start_session)

        self.playwright = await async_playwright().start()
        self.browser = await self.playwright.chromium.connect_over_cdp(ws_url)
        self.context = self.browser.contexts[0]

        await self.context.add_init_script(await load_js_script('unlockShadowDom.js'))

        self.page = self.context.pages[0] if self.context.pages else await self.context.new_page()
        self.page.set_default_timeout(settings.browser.action_timeout_s * 1000)
        self.page.set_default_navigation_timeout(settings.browser.page_load_timeout_s * 1000)

        self.process_list = []

    async def stop(self) -> None:
        """Close the page, disconnect and stop the cloud browser"""

        try:
            if self.browser:
                await self.browser.close()
        except:
            pass
        self.browser = None
        self.context = None
        self.page = None

        try:
            if self.playwright:
                await self.playwright.stop()
        except:
            pass
        self.playwright = None

        if self._session_id:
            try:
                await asyncio.to_thread(self._call, f"/profiles/{self._session_id}/stop")
            except:
                pass
            self._session_id = None

        self.process_list = None
