import asyncio
import base64
import json
import logging
import os
import shutil
import socket
import subprocess
import tempfile
import time
import urllib.error
import urllib.request
from typing import Any, Dict, Optional, Tuple

import psutil

from config.settings import settings
from engines.base import BrowserEngine, NavigationResult

logger = logging.getLogger(__name__)


def _find_free_port() -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def _resolve_diting_binary(explicit: Optional[str]) -> str:
    candidates = [
        explicit,
        os.environ.get("DITING_BINARY"),
        shutil.which("diting"),
        os.path.expanduser("~/.local/bin/diting"),
    ]
    for path in candidates:
        if path and os.path.isfile(path) and os.access(path, os.X_OK):
            return path
    raise FileNotFoundError(
        "Diting binary not found. Build it from the public source at "
        "https://github.com/yinnho/diting "
        "(git clone https://github.com/yinnho/diting.git && cd diting && "
        "cargo build --release --features stealth,screenshot), then place "
        "target/release/diting in PATH or set DITING_BINARY."
    )


class DitingEngine(BrowserEngine):
    """BrowserEngine adapter for Diting (https://github.com/yinnho/diting)."""

    def __init__(
        self,
        name: str = "diting_headless",
        binary_path: Optional[str] = None,
        headless: bool = True,
        proxy: Optional[Dict[str, str]] = None,
        **kwargs,
    ):
        super().__init__(name, proxy)
        self._explicit_binary = binary_path
        self.headless = headless
        self.bind: Optional[str] = None
        self.base_url: Optional[str] = None
        self._proc: Optional[subprocess.Popen] = None
        self._cookie_dir: Optional[str] = None
        self._session_id: Optional[str] = None
        self._opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))

    @property
    def supported_proxy_protocols(self) -> list[str]:
        return ["http", "https", "socks5"]

    def _http_json(
        self,
        method: str,
        path: str,
        body: Optional[dict] = None,
        timeout: Optional[float] = None,
    ) -> dict:
        if not self.base_url:
            raise RuntimeError("DitingEngine has not been started")
        url = f"{self.base_url}{path}"
        data = json.dumps(body).encode("utf-8") if body is not None else None
        headers = {"Content-Type": "application/json"} if data is not None else {}
        req = urllib.request.Request(url, data=data, headers=headers, method=method)
        req_timeout = timeout if timeout is not None else float(settings.browser.action_timeout_s)
        try:
            with self._opener.open(req, timeout=req_timeout) as resp:
                raw = resp.read().decode("utf-8", errors="replace")
                return json.loads(raw) if raw else {}
        except urllib.error.HTTPError as e:
            err_body = e.read().decode("utf-8", errors="replace")
            raise RuntimeError(f"Diting HTTP {e.code} on {method} {path}: {err_body}") from e

    async def _req(
        self,
        method: str,
        path: str,
        body: Optional[dict] = None,
        timeout: Optional[float] = None,
    ) -> dict:
        return await asyncio.to_thread(self._http_json, method, path, body, timeout)

    def _proxy_url(self) -> Optional[str]:
        if not self.proxy:
            return None
        protocol = self.proxy.get("protocol", "http")
        host = self.proxy["host"]
        port = self.proxy["port"]
        if self.proxy.get("username") and self.proxy.get("password"):
            return f"{protocol}://{self.proxy['username']}:{self.proxy['password']}@{host}:{port}"
        return f"{protocol}://{host}:{port}"

    async def start(self) -> None:
        self._start_time = time.time()
        binary = _resolve_diting_binary(self._explicit_binary)
        port = _find_free_port()
        self.bind = f"127.0.0.1:{port}"
        self.base_url = f"http://{self.bind}"
        self._cookie_dir = tempfile.mkdtemp(prefix="diting_bench_")

        env = os.environ.copy()
        env["DITING_BIND"] = self.bind
        env["DITING_COOKIE_STORE_DIR"] = self._cookie_dir
        proxy_url = self._proxy_url()
        if proxy_url:
            env["DITING_PROXY"] = proxy_url
        else:
            env.pop("DITING_PROXY", None)

        self._proc = subprocess.Popen(
            [binary],
            env=env,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        self.process_list = [psutil.Process(self._proc.pid)]

        deadline = time.time() + 15.0
        while time.time() < deadline:
            if self._proc.poll() is not None:
                raise RuntimeError(f"Diting exited prematurely with code {self._proc.returncode}")
            try:
                await self._req("GET", "/health", timeout=2.0)
                break
            except Exception:
                await asyncio.sleep(0.15)
        else:
            await self.stop()
            raise RuntimeError("Diting failed to become healthy within 15s")

        resp = await self._req(
            "POST",
            "/session/create",
            {"use_proxy": bool(proxy_url), "ttl_secs": 1800},
        )
        self._session_id = resp["session_id"]
        self.browser = self._session_id
        logger.info(f"Diting engine started: {self.name} ({self.bind}, session={self._session_id})")

    async def stop(self) -> None:
        if self._session_id and self.base_url:
            try:
                await self._req("POST", f"/session/{self._session_id}/close", {}, timeout=5.0)
            except Exception as e:
                logger.debug(f"Error closing Diting session: {e}")
            self._session_id = None

        if self._proc:
            try:
                self._proc.terminate()
                self._proc.wait(timeout=5)
            except Exception:
                try:
                    self._proc.kill()
                except Exception:
                    pass
            self._proc = None

        if self._cookie_dir:
            shutil.rmtree(self._cookie_dir, ignore_errors=True)
            self._cookie_dir = None

        self.process_list = []
        self.browser = None
        self.bind = None
        self.base_url = None

    async def navigate(self, url: str) -> NavigationResult:
        t0 = time.time()
        nav_timeout = float(settings.browser.page_load_timeout_s)
        resp = await self._req(
            "POST",
            f"/session/{self._session_id}/navigate",
            {"url": url},
            timeout=nav_timeout,
        )
        dt = time.time() - t0
        final_url = resp.get("url") or url
        return NavigationResult(
            url=final_url,
            load_time=dt,
            success=True,
            headers={},
        )

    async def reload_page(self) -> NavigationResult:
        current_url = await self.execute_js("return location.href;")
        if isinstance(current_url, str) and current_url:
            return await self.navigate(current_url)
        t0 = time.time()
        await self.execute_js("location.reload();")
        return NavigationResult(
            url="",
            load_time=time.time() - t0,
            success=True,
            headers={},
        )

    async def locator(self, css_selector: str) -> Tuple[bool, str]:
        res = await self.execute_js(
            f"const el = document.querySelector({json.dumps(css_selector)}); "
            "return el ? el.outerHTML : null;"
        )
        return (res is not None, res or "")

    async def get_page_content(self) -> str:
        res = await self.execute_js(
            "return document.documentElement ? document.documentElement.outerHTML : '';"
        )
        return res if isinstance(res, str) else ""

    async def execute_js(self, script: str) -> Any:
        wrapped = f"(function() {{\n{script}\n}})()"
        action_timeout = float(settings.browser.action_timeout_s)
        resp = await self._req(
            "POST",
            f"/session/{self._session_id}/eval",
            {"script": wrapped, "timeout_ms": int(action_timeout * 1000)},
            timeout=action_timeout + 5.0,
        )
        return resp.get("result")

    async def screenshot(self, path: str) -> None:
        resp = await self._req(
            "POST",
            f"/session/{self._session_id}/screenshot",
            {"full_page": False},
        )
        b64 = resp.get("image_base64") or resp.get("data") or resp.get("png_base64")
        if b64:
            os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
            with open(path, "wb") as f:
                f.write(base64.b64decode(b64))
