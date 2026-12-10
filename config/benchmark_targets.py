from typing import List, Dict, Callable

from pydantic import BaseModel, Field

from utils.targets.browser_data.creepjs import extract_creepjs_data
from utils.targets.browser_data.ipify import extract_ipify_data
from utils.targets.browser_data.recaptcha_score import extract_recaptcha_score
from utils.targets.check_bypass.amazon import check_amazon_bypass
from utils.targets.check_bypass.cloudflare_protected import check_cloudflare_bypass
from utils.targets.check_bypass.datadome_protected import check_datadome_bypass
from utils.targets.check_bypass.datadome_protected_2 import check_datadome2_bypass
from utils.targets.check_bypass.google_search import check_google_search_bypass
from utils.targets.check_bypass.akamai_protected import check_akamai_bypass
from utils.targets.check_bypass.kasada_protected import check_kasada_bypass
from utils.targets.check_bypass.perimeterx_protected import check_perimeterx_bypass
from utils.targets.check_bypass.reddit import check_reddit_bypass
from utils.targets.check_bypass.imperva_protected import check_imperva_bypass
from utils.targets.check_bypass.shape_protected import check_shape_bypass
from utils.targets.check_bypass.ticketmaster import check_ticketmaster_bypass
from utils.targets.detection.apivoid import check_apivoid
from utils.targets.detection.browserscan import check_browserscan
from utils.targets.detection.cleantalk import check_cleantalk
from utils.targets.detection.creepjs import check_creepjs
from utils.targets.detection.deviceandbrowserinfo import check_deviceandbrowserinfo
from utils.targets.detection.fingerprint_scan import check_fingerprint_scan
from utils.targets.detection.pixelscan import check_pixelscan
from utils.targets.detection.sannysoft import check_sannysoft
from utils.targets.detection.scrapfly import check_scrapfly


class Target(BaseModel):
    """Configuration for a test target"""

    name: str = Field(..., description="Target name")
    url: str = Field(..., description="Target URL")
    check_function: str = Field(..., description="Function name to check the target")
    description: str = Field(default="", description="Target description")
    attempts: int = Field(default=1, ge=1, description="Sessions to test in, each with a fresh profile and proxy "
                                                        "session; the result is the majority of them")

    model_config = {"extra": "ignore"}


class BypassTargetsSettings(BaseModel):
    """Configuration for bypass targets"""

    targets: List[Target] = Field(
        default_factory=lambda: [
            Target(
                name="google_search",
                url="https://www.google.com/search?q=what+is+my+user+agent",
                check_function="check_google_search_bypass",
                description="Google Search bypass test"
            ),
            Target(
                name="cloudflare_protected",
                url="https://community.cloudflare.com",
                check_function="check_cloudflare_bypass",
                description="Cloudflare protection bypass test"
            ),
            Target(
                name="datadome_protected",
                url="https://datadome.co/customers-stories/",
                check_function="check_datadome_bypass",
                description="DataDome protection bypass test"
            ),
            Target(
                name="datadome_protected_2",
                url="https://www.hermes.com/",
                check_function="check_datadome2_bypass",
                description="DataDome protection bypass test (alternative)"
            ),
            Target(
                name="amazon_product",
                url="https://a.co/d/21FTKNR",
                check_function="check_amazon_bypass",
                description="Amazon captcha bypass test"
            ),
            Target(
                name="ticketmaster",
                url="https://www.ticketmaster.com/",
                check_function="check_ticketmaster_bypass",
                description="Ticketmaster (Kasada) bypass test"
            ),
            Target(
                name="akamai_protected",
                url="https://www.mrporter.com",
                check_function="check_akamai_bypass",
                description="Akamai Bot Manager bypass test (Mr Porter)"
            ),
            Target(
                name="perimeterx_protected",
                url="https://www.priceline.com",
                check_function="check_perimeterx_bypass",
                description="PerimeterX (HUMAN Security) bypass test (Priceline)"
            ),
            Target(
                name="kasada_protected",
                url="https://www.wizzair.com",
                check_function="check_kasada_bypass",
                description="Kasada bypass test (Wizz Air, AWS WAF CAPTCHA in front)"
            ),
            Target(
                name="imperva_protected",
                url="https://www.iaai.com/",
                check_function="check_imperva_bypass",
                description="Imperva bypass test (IAA)"
            ),
            Target(
                name="shape_protected",
                url="https://www.nordstrom.com/",
                check_function="check_shape_bypass",
                description="Shape / F5 bypass test (Nordstrom)"
            ),
            Target(
                name="reddit",
                url="https://www.reddit.com/",
                check_function="check_reddit_bypass",
                description="Reddit bypass test (its blocks vary between proxy sessions)",
                attempts=3
            ),
        ]
    )

    checkers: Dict[str, Callable] = Field(
        default_factory=lambda: {
            "check_google_search_bypass": check_google_search_bypass,
            "check_cloudflare_bypass": check_cloudflare_bypass,
            "check_datadome_bypass": check_datadome_bypass,
            "check_datadome2_bypass": check_datadome2_bypass,
            "check_amazon_bypass": check_amazon_bypass,
            "check_ticketmaster_bypass": check_ticketmaster_bypass,
            "check_akamai_bypass": check_akamai_bypass,
            "check_perimeterx_bypass": check_perimeterx_bypass,
            "check_kasada_bypass": check_kasada_bypass,
            "check_imperva_bypass": check_imperva_bypass,
            "check_shape_bypass": check_shape_bypass,
            "check_reddit_bypass": check_reddit_bypass,
        }
    )

    model_config = {"extra": "ignore"}


class BrowserDataTargetsSettings(BaseModel):
    """Configuration for browser data extraction targets"""

    targets: List[Target] = Field(
        default_factory=lambda: [
            Target(
                name="recaptcha_score",
                url="https://recaptcha-demo.appspot.com/recaptcha-v3-request-scores.php",
                check_function="extract_recaptcha_score",
                description="reCAPTCHA v3 score extraction"
            ),
            Target(
                name="creepjs",
                url="https://abrahamjuliot.github.io/creepjs/",
                check_function="extract_creepjs_data",
                description="CreepJS fingerprinting data extraction"
            ),
            Target(
                name="ipify",
                url="https://api.ipify.org?format=json",
                check_function="extract_ipify_data",
                description="IP information extraction"
            )
        ]
    )

    checkers: Dict[str, Callable] = Field(
        default_factory=lambda: {
            "extract_recaptcha_score": extract_recaptcha_score,
            "extract_creepjs_data": extract_creepjs_data,
            "extract_ipify_data": extract_ipify_data
        }
    )

    model_config = {"extra": "ignore"}


class DetectionTargetsSettings(BaseModel):
    """Configuration for bot detection test sites (each one classifies the browser as human, suspicious or bot)"""

    targets: List[Target] = Field(
        default_factory=lambda: [
            Target(
                name="cleantalk",
                url="https://cleantalk.org/am-i-a-bot",
                check_function="check_cleantalk",
                description="CleanTalk Human Score"
            ),
            Target(
                name="scrapfly",
                url="https://scrapfly.io/web-scraping-tools/automation-detector",
                check_function="check_scrapfly",
                description="Scrapfly automation detector"
            ),
            Target(
                name="browserscan",
                url="https://www.browserscan.net/bot-detection",
                check_function="check_browserscan",
                description="BrowserScan bot detection"
            ),
            Target(
                name="apivoid",
                url="https://www.apivoid.com/tools/bot-detection-test/",
                check_function="check_apivoid",
                description="APIVoid bot detection risk score"
            ),
            Target(
                name="pixelscan",
                url="https://pixelscan.net/bot-check",
                check_function="check_pixelscan",
                description="Pixelscan bot check"
            ),
            Target(
                name="sannysoft",
                url="https://bot.sannysoft.com/",
                check_function="check_sannysoft",
                description="Sannysoft bot test"
            ),
            Target(
                name="creepjs_headless",
                url="https://abrahamjuliot.github.io/creepjs/",
                check_function="check_creepjs",
                description="CreepJS headless and stealth detection"
            ),
            Target(
                name="deviceandbrowserinfo",
                url="https://deviceandbrowserinfo.com/are_you_a_bot",
                check_function="check_deviceandbrowserinfo",
                description="DeviceAndBrowserInfo bot detection"
            ),
            Target(
                name="fingerprint_scan",
                url="https://fingerprint-scan.com/",
                check_function="check_fingerprint_scan",
                description="Fingerprint-Scan bot score"
            ),
        ]
    )

    checkers: Dict[str, Callable] = Field(
        default_factory=lambda: {
            "check_cleantalk": check_cleantalk,
            "check_scrapfly": check_scrapfly,
            "check_browserscan": check_browserscan,
            "check_apivoid": check_apivoid,
            "check_pixelscan": check_pixelscan,
            "check_sannysoft": check_sannysoft,
            "check_creepjs": check_creepjs,
            "check_deviceandbrowserinfo": check_deviceandbrowserinfo,
            "check_fingerprint_scan": check_fingerprint_scan,
        }
    )

    model_config = {"extra": "ignore"}


class BenchmarkTargetsSettings(BaseModel):
    """Benchmark targets configuration"""

    bypass_targets: BypassTargetsSettings = Field(default_factory=BypassTargetsSettings)
    browser_data_targets: BrowserDataTargetsSettings = Field(default_factory=BrowserDataTargetsSettings)
    detection_targets: DetectionTargetsSettings = Field(default_factory=DetectionTargetsSettings)

    model_config = {"extra": "ignore"}


benchmark_targets_config = BenchmarkTargetsSettings()
