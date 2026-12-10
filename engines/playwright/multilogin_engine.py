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

# fingerprint parts Multilogin replaces; timezone, geolocation, locale and WebRTC follow the proxy's IP
MASKED_FLAGS = [
    "audio_masking", "fonts_masking", "geolocation_masking", "graphics_masking", "localization_masking",
    "media_devices_masking", "navigator_masking", "ports_masking", "screen_masking", "timezone_masking",
    "webrtc_masking",
]


class MultiloginEngine(PlaywrightBase):
    def __init__(
            self,
            name: str = "multilogin_mimic",
            api_token: str = "",
            launcher_url: str = "https://launcher.mlx.yt:45001",
            headless: bool = False,
            proxy: Optional[Dict[str, str]] = None,
            **kwargs
    ):
        """
        Initialize the MultiloginEngine with the given parameters

        Every start launches a quick (one-time) Mimic profile with a Linux fingerprint (the OS it really runs on;
        timezone, geolocation, language and WebRTC from the proxy's IP) through the launcher of the running
        Multilogin X agent. Multilogin deletes quick profiles when they stop. Requires a plan with automation.

        :param name: Name of the engine instance
        :param api_token: Multilogin X automation token
        :param launcher_url: Launcher API of the running Multilogin X agent
        :param headless: Whether to run the browser in headless mode
        :param proxy: Proxy settings, if any
        """

        super().__init__(name, "chromium", None, headless, proxy)
        self._api_token = api_token
        self._launcher_url = launcher_url.rstrip("/")
        self._profile_id: Optional[str] = None

    @property
    def supported_proxy_protocols(self) -> list[str]:
        return ["http", "socks5"]

    def _call(self, method: str, path: str, body: Optional[dict] = None) -> dict:
        """Call the Multilogin X launcher API"""

        req = Request(self._launcher_url + path, data=json.dumps(body).encode("utf-8") if body is not None else None,
                      method=method, headers={"Authorization": f"Bearer {self._api_token}",
                                              "Content-Type": "application/json", "Accept": "application/json"})
        try:
            with urlopen(req, timeout=180) as resp:
                return json.loads(resp.read() or b"{}")
        except HTTPError as e:
            raise RuntimeError(f"Multilogin launcher {path} failed: {e.code} {e.read()[:300]!r}")

    def _start_profile(self) -> str:
        """Start a quick profile and return its CDP URL"""

        if not self._api_token:
            raise RuntimeError("MULTILOGIN_API_TOKEN is not set")

        flags = {flag: "mask" for flag in MASKED_FLAGS}
        flags.update({"geolocation_popup": "prompt", "canvas_noise": "natural", "graphics_noise": "natural",
                      "proxy_masking": "custom" if self.proxy else "disabled"})
        fingerprint: dict = {}
        if not self.headless:
            # without a GPU, headed Mimic creates no WebGL context at all; let it fall back to SwiftShader like headless
            fingerprint["cmd_params"] = {"params": [{"flag": "use-angle", "value": "swiftshader"},
                                                    {"flag": "enable-unsafe-swiftshader", "value": "true"}]}
        parameters: dict = {"flags": flags, "fingerprint": fingerprint, "storage": {"is_local": True}}
        if self.proxy:
            parameters["proxy"] = {
                "type": self.proxy["protocol"],
                "host": self.proxy["host"],
                "port": int(self.proxy["port"]),
                "username": self.proxy.get("username", ""),
                "password": self.proxy.get("password", ""),
            }

        started = self._call("POST", "/api/v3/profile/quick", {
            "browser_type": "mimic",
            "os_type": "linux",
            "automation": "playwright",
            "is_headless": self.headless,
            "parameters": parameters,
        })
        data = started.get("data") or {}
        if not data.get("port"):
            raise RuntimeError(f"Multilogin failed to launch the profile: {started}")
        self._profile_id = data["id"]
        return f"http://127.0.0.1:{data['port']}"

    async def start(self) -> None:
        """Launch a quick Multilogin profile and connect via CDP"""

        self._start_time = asyncio.get_event_loop().time()

        parent_process = psutil.Process(os.getpid())
        process_children_before = parent_process.children(recursive=True)

        cdp_url = await asyncio.to_thread(self._start_profile)

        self.playwright = await async_playwright().start()
        self.browser = await self.playwright.chromium.connect_over_cdp(cdp_url)
        self.context = self.browser.contexts[0]

        await self.context.add_init_script(await load_js_script('unlockShadowDom.js'))

        self.page = await self.context.new_page()
        self.page.set_default_timeout(settings.browser.action_timeout_s * 1000)
        self.page.set_default_navigation_timeout(settings.browser.page_load_timeout_s * 1000)

        process_children_after = parent_process.children(recursive=True)
        self.process_list = find_new_child_processes(process_children_before, process_children_after)

    async def stop(self) -> None:
        """Close the page, disconnect and stop the profile (Multilogin deletes quick profiles on stop)"""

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
                await asyncio.to_thread(self._call, "GET", f"/api/v1/profile/stop/p/{self._profile_id}")
            except:
                pass
            self._profile_id = None

        self.process_list = None
