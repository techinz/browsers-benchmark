from typing import List, Dict, Any

from pydantic import BaseModel, Field
from pydantic_settings import BaseSettings

from config.settings import settings
from engines.nodriver.nodriver_engine import NoDriverEngine
from engines.nodriver.seleniumbase_engine import SeleniumbaseEngine
from engines.nodriver.zendriver_engine import ZenDriverEngine
from engines.playwright.adspower_engine import AdsPowerEngine
from engines.playwright.camoufox_engine import CamoufoxEngine
from engines.playwright.invisible_playwright_engine import InvisiblePlaywrightEngine
from engines.playwright.cloakbrowser_engine import CloakBrowserEngine
from engines.playwright.clearcote_engine import ClearcoteEngine
from engines.playwright.dolphin_anty_engine import DolphinAntyEngine
from engines.playwright.gologin_engine import GoLoginEngine
from engines.playwright.kameleo_engine import KameleoEngine
from engines.playwright.multilogin_engine import MultiloginEngine
from engines.playwright.octo_engine import OctoEngine
from engines.playwright.shardbrowser_engine import ShardBrowserEngine
from engines.playwright.surfsky_engine import SurfskyEngine
from engines.playwright.patchright_engine import PatchrightEngine
from engines.playwright.playwright_engine import PlaywrightEngine
from engines.playwright.tf_playwright_stealth_engine import TfPlaywrightStealthEngine
from engines.selenium.selenium_engine import SeleniumEngine
from engines.pydoll.pydoll_engine import PydollEngine
from engines.diting.diting_engine import DitingEngine


class EngineConfig(BaseModel):
    """Configuration for a browser engine"""

    class_name: str = Field(..., description="Engine class name")
    params: Dict[str, Any] = Field(default_factory=dict, description="Engine parameters")

    model_config = {"extra": "ignore"}


class EnginesSettings(BaseSettings):
    """Configuration for all browser engines"""

    engines: List[Dict[str, Any]] = Field(
        default_factory=list,
        description="List of engine configurations"
    )

    def __init__(self, **data):
        super().__init__(**data)
        self._initialize_engines()

    def _initialize_engines(self) -> None:
        """Initialize default engine configurations"""

        base_engines = [
            {
                "class": PlaywrightEngine,
                "params": {"headless": True, "name": "playwright-chrome_headless", "browser_type": "chromium"}
            },
            {
                "class": PlaywrightEngine,
                "params": {"headless": False, "name": "playwright-chrome", "browser_type": "chromium"}
            },
            {
                "class": PlaywrightEngine,
                "params": {"headless": True, "name": "playwright-firefox_headless", "browser_type": "firefox"}
            },
            {
                "class": PlaywrightEngine,
                "params": {"headless": False, "name": "playwright-firefox", "browser_type": "firefox"}
            },
            {
                "class": CamoufoxEngine,
                "params": {"headless": True, "name": "camoufox_headless"}
            },
            {
                "class": CamoufoxEngine,
                "params": {"headless": False, "name": "camoufox"}
            },
            {
                "class": InvisiblePlaywrightEngine,
                "params": {"headless": True, "name": "invisible-playwright_headless"}
            },
            {
                "class": InvisiblePlaywrightEngine,
                "params": {"headless": False, "name": "invisible-playwright"}
            },
            {
                "class": CloakBrowserEngine,
                "params": {"headless": True, "name": "cloakbrowser_headless",
                           "license_key": settings.CLOAKBROWSER_LICENSE_KEY}
            },
            {
                "class": CloakBrowserEngine,
                "params": {"headless": False, "name": "cloakbrowser",
                           "license_key": settings.CLOAKBROWSER_LICENSE_KEY}
            },
            {
                "class": ClearcoteEngine,
                "params": {"headless": True, "name": "clearcote_headless"}
            },
            {
                "class": ClearcoteEngine,
                "params": {"headless": False, "name": "clearcote"}
            },
            {
                "class": ShardBrowserEngine,
                "params": {"headless": True, "name": "shardbrowser_headless"}
            },
            {
                "class": ShardBrowserEngine,
                "params": {"headless": False, "name": "shardbrowser"}
            },
            {
                "class": TfPlaywrightStealthEngine,
                "params": {"headless": True, "name": "tf-playwright-stealth-chromium_headless",
                           "browser_type": "chromium"}
            },
            {
                "class": TfPlaywrightStealthEngine,
                "params": {"headless": False, "name": "tf-playwright-stealth-chromium", "browser_type": "chromium"}
            },
            {
                "class": TfPlaywrightStealthEngine,
                "params": {"headless": True, "name": "tf-playwright-stealth-firefox_headless",
                           "browser_type": "firefox"}
            },
            {
                "class": TfPlaywrightStealthEngine,
                "params": {"headless": False, "name": "tf-playwright-stealth-firefox", "browser_type": "firefox"}
            },
            {
                "class": PatchrightEngine,
                "params": {"headless": True, "name": "patchright_headless"}
            },
            {
                "class": PatchrightEngine,
                "params": {"headless": False, "name": "patchright"}
            },
            {
                "class": SeleniumEngine,
                "params": {"headless": True, "name": "selenium-chrome_headless__no_proxy", "browser_type": "chrome"}
            },
            {
                "class": SeleniumEngine,
                "params": {"headless": False, "name": "selenium-chrome__no_proxy", "browser_type": "chrome"}
            },
            {
                "class": NoDriverEngine,
                "params": {"headless": True, "name": "nodriver-chrome_headless", "browser_type": "chrome"}
            },
            {
                "class": NoDriverEngine,
                "params": {"headless": False, "name": "nodriver-chrome", "browser_type": "chrome"}
            },
            {
                "class": ZenDriverEngine,
                "params": {"headless": True, "name": "zendriver-chrome_headless", "browser_type": "chrome"}
            },
            {
                "class": ZenDriverEngine,
                "params": {"headless": False, "name": "zendriver-chrome", "browser_type": "chrome"}
            },
            {
                "class": PydollEngine,
                "params": {"headless": True, "name": "pydoll-chrome_headless", "browser_type": "chrome"}
            },
            {
                "class": PydollEngine,
                "params": {"headless": False, "name": "pydoll-chrome", "browser_type": "chrome"}
            },
            {
                "class": DitingEngine,
                "params": {"headless": True, "name": "diting_headless"}
            },
            {
                "class": SeleniumbaseEngine,
                "params": {"name": "seleniumbase-cdp-chrome"}
            },
            {
                "class": AdsPowerEngine,
                "params": {"name": "adspower", "headless": False,
                           "api_key": settings.ADSPOWER_API_KEY,
                           "base_url": settings.ADSPOWER_BASE_URL,
                           "group_id": settings.ADSPOWER_GROUP_ID}
            },
            {
                "class": AdsPowerEngine,
                "params": {"name": "adspower_headless", "headless": True,
                           "api_key": settings.ADSPOWER_API_KEY,
                           "base_url": settings.ADSPOWER_BASE_URL,
                           "group_id": settings.ADSPOWER_GROUP_ID}
            },
            {
                "class": DolphinAntyEngine,
                "params": {"name": "dolphin_anty", "headless": False,
                           "api_token": settings.DOLPHIN_API_TOKEN,
                           "local_api_url": settings.DOLPHIN_LOCAL_API_URL,
                           "browser_version": settings.DOLPHIN_BROWSER_VERSION}
            },
            {
                "class": DolphinAntyEngine,
                "params": {"name": "dolphin_anty_headless", "headless": True,
                           "api_token": settings.DOLPHIN_API_TOKEN,
                           "local_api_url": settings.DOLPHIN_LOCAL_API_URL,
                           "browser_version": settings.DOLPHIN_BROWSER_VERSION}
            },
            {
                "class": KameleoEngine,
                "params": {"name": "kameleo_chroma", "headless": False, "base_url": settings.KAMELEO_BASE_URL}
            },
            {
                "class": KameleoEngine,
                "params": {"name": "kameleo_chroma_headless", "headless": True, "base_url": settings.KAMELEO_BASE_URL}
            },
            {
                "class": GoLoginEngine,
                "params": {"name": "gologin", "headless": False, "api_token": settings.GOLOGIN_API_TOKEN}
            },
            {
                "class": GoLoginEngine,
                "params": {"name": "gologin_headless", "headless": True, "api_token": settings.GOLOGIN_API_TOKEN}
            },
            {
                "class": OctoEngine,
                "params": {"name": "octo_browser", "headless": False, "local_api_url": settings.OCTO_LOCAL_API_URL}
            },
            {
                "class": OctoEngine,
                "params": {"name": "octo_browser_headless", "headless": True, "local_api_url": settings.OCTO_LOCAL_API_URL}
            },
            {
                "class": MultiloginEngine,
                "params": {"name": "multilogin_mimic", "headless": False, "api_token": settings.MULTILOGIN_API_TOKEN,
                           "launcher_url": settings.MULTILOGIN_LAUNCHER_URL}
            },
            {
                "class": MultiloginEngine,
                "params": {"name": "multilogin_mimic_headless", "headless": True,
                           "api_token": settings.MULTILOGIN_API_TOKEN, "launcher_url": settings.MULTILOGIN_LAUNCHER_URL}
            },
            {
                "class": SurfskyEngine,
                "params": {"name": "surfsky", "api_token": settings.SURFSKY_API_TOKEN,
                           "base_url": settings.SURFSKY_API_BASE_URL}
            }
        ]
        self.engines.extend(base_engines)

    model_config = {"extra": "ignore"}


engines_config = EnginesSettings()
