# Browser Engine Benchmark

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

<a href="https://undetectedlabs.com/benchmark"><img width="100%" alt="Stock Playwright in headless Chrome scores 0.1 and gets caught by 9 of 9 bot tests; invisible-playwright scores 89.2 and opens 80% of protected sites" src=".github/assets/benchmark-hero.png" /></a>

This benchmark runs browser automation engines and antidetect browsers against real anti-bot systems (Cloudflare, DataDome, Akamai, Kasada, PerimeterX and others) and 9 public bot detection tests. Each setup gets a score out of 100, plus its memory and CPU use.

## 📊 Results

**Full results of every run are at [undetectedlabs.com/benchmark](https://undetectedlabs.com/benchmark).** This README keeps only the top 10. The site has the rest:

- every setup, filterable by headed or headless and open source or proprietary
- every protected site for every engine, with a screenshot of the page the engine got
- [any two setups side by side](https://undetectedlabs.com/benchmark/compare)
- [a separate ranking of antidetect browsers](https://undetectedlabs.com/benchmark/antidetect-browsers): AdsPower, Dolphin Anty, Kameleo, Octo Browser, GoLogin and Surfsky
- what changed since the previous run

Top 10 from the December 9, 2026 run:

| # | Setup | Score | Bypass rate | Caught by bot tests |
|--:|-------|------:|------------:|--------------------:|
| 1 | invisible-playwright | 91.7 | 83% | 0 of 9 |
| 2 | invisible-playwright, headless | 90.8 | 83% | 0 of 9 |
| 3 | Camoufox | 89.0 | 83% | 0 of 9 |
| 4 | Camoufox, headless | 84.7 | 75% | 0 of 9 |
| 5 | AdsPower, headless | 81.9 | 83% | 0 of 9 |
| 6 | Clearcote | 81.4 | 75% | 0 of 9 |
| 7 | CloakBrowser | 81.1 | 75% | 1 of 9 |
| 8 | Dolphin Anty | 79.2 | 75% | 0 of 9 |
| 9 | ShardBrowser, headless | 77.8 | 67% | 0 of 9 |
| 10 | Clearcote, headless | 77.3 | 67% | 0 of 9 |

The score is the average of the bypass rate and 100 minus the detection risk. All runs happen on a Linux server without a GPU, where Chromium-based browsers often get no WebGL at all: antidetect browsers are launched with a software WebGL fallback (they show it as a real GPU), library engines run as they are. This run used one static ISP proxy for every engine; GoLogin and Octo Browser are not in it.

**[See all setups, per-site results and screenshots →](https://undetectedlabs.com/benchmark)**

## 🧰 Free tools on undetectedlabs.com

The benchmark is one part of the site. The rest is free tools for checking your own scraper or browser, no sign-up:

- [Anti-bot Detector](https://undetectedlabs.com/tools/detector) - paste a URL to see which anti-bot the site uses and which browsers from the benchmark get past it
- [Stealth Check](https://undetectedlabs.com/tools/stealth) - open it from your automation to find leaks (CDP, webdriver, workers) and how to fix them
- [Fingerprint Echo](https://undetectedlabs.com/tools/echo) - JA4, HTTP/2 fingerprint and header order of your client, next to a real browser of the same version
- [Proxy Checker](https://undetectedlabs.com/tools/proxy) - network type, proxy and VPN flags, ASN and location of your IP, and whether your browser or DNS gives the proxy away
- [CAPTCHA Score Tester](https://undetectedlabs.com/tools/captcha) - the reCAPTCHA v3 score and Turnstile result your browser gets
- [Solver directory](https://undetectedlabs.com/solvers) - which services solve which captcha or anti-bot, with prices side by side
- [Anti-bot guides](https://undetectedlabs.com/guides) and [anti-bot by site](https://undetectedlabs.com/sites) - how DataDome, Cloudflare, Akamai, PerimeterX and Kasada catch bots, and which one a given site runs

<i>Need it built for you? [Custom scraping and automation](https://undetectedlabs.com/custom-scraping).</i>

## 🚀 What it tests
### Protection systems
- **Cloudflare** 
- **DataDome**   
- **Amazon** 
- **Google Search** 
- **Ticketmaster (Kasada)**
- **Akamai**
- **PerimeterX / HUMAN Security**
- **Kasada (Wizz Air)** - AWS WAF CAPTCHA in front
- **Imperva (IAA)**
- **Shape / F5 (Nordstrom)**
- **Reddit** - the feed has to load more posts too; tested in 3 sessions (fresh profile and proxy session each), passes if most of them pass
- <i>More systems coming soon</i>


### Bot detection tests
<details>
<summary>9 public test sites, and how their verdicts are counted</summary>

Each site's own verdict is used, mapped to ✅ looks human, ⚠️ suspicious or ❌ detected as bot:
- **CleanTalk** - Human Score (80+ human, 50-79 needs review, below 50 bot)
- **Scrapfly** - automation signals (any DETECTED - bot, any SUSPICIOUS - suspicious)
- **BrowserScan** - bot detection checks (any Abnormal - bot)
- **APIVoid** - risk score and level (also weighs the IP reputation)
- **Pixelscan** - "You're Definitely a Human" or "Bot Behavior Detected"
- **Sannysoft** - passed/warn/failed checks
- **CreepJS** - headless and stealth detection (any non-zero percentage - bot)
- **DeviceAndBrowserInfo** - isBot and the individual detection signals
- **Fingerprint-Scan** - bot score categories (any HIGH - bot, any MEDIUM - suspicious)

Pages are only read (and buttons clicked) through JavaScript, the same way for every engine, so there is no real mouse movement - sites that score interaction see none.

Each engine also gets a **detection risk** (0 - human, 100 - bot): the average over the tests of the site's own score where it has one (CleanTalk, APIVoid, CreepJS, Fingerprint-Scan), otherwise its verdict (✅ 0, ⚠️ 50, ❌ 100). It ranks the engines, so a suspicious result counts too, not only an outright detection.
</details>

### Browser engines
- <a href="https://www.adspower.com">**AdsPower**</a> - <b>(Proprietary)</b> Anti-detect browser with per-profile fingerprinting. Requires AdsPower desktop app running locally and an API key.
- <a href="https://dolphin-anty.com">**Dolphin Anty**</a> - <b>(Proprietary)</b> Anti-detect browser with fingerprints generated by Dolphin. Requires the Dolphin Anty app running and an API token (paid plan).
- <a href="https://kameleo.io">**Kameleo**</a> - <b>(Proprietary)</b> Anti-detect browser (Chroma kernel) driven through its Local API. The free plan is enough; runs from the desktop app or its Docker image.
- <a href="https://multilogin.com">**Multilogin X**</a> - <b>(Proprietary)</b> Anti-detect browser (Mimic, Chromium-based) driven through the launcher of the Multilogin X agent with quick (one-time) profiles, timezone, geolocation, language and WebRTC follow the proxy. Requires a plan with automation
- <a href="https://gologin.com">**GoLogin**</a> - <b>(Proprietary)</b> Anti-detect browser (Orbita) run locally through its Python SDK, timezone, geolocation and language follow the proxy. Requires an API token
- <a href="https://octobrowser.net">**Octo Browser**</a> - <b>(Proprietary)</b> Anti-detect browser driven through the Local API of its app with one-time profiles (fingerprint geo follows the proxy). Requires a plan with API access
- <a href="https://surfsky.io">**Surfsky**</a> - <b>(Proprietary, cloud)</b> Anti-detect cloud browser connected over CDP, timezone, languages and geolocation follow the proxy. Runs on Surfsky's machines, so there is no headless variant and no local resource usage
- <a href="https://playwright.dev">**Playwright**</a> - <b>(Open-Source)</b> Microsoft's automation framework (Chrome, Firefox, Safari)
- <a href="https://camoufox.com">**Camoufox**</a> - <b>(Open-Source)</b> Playwright-based
- <a href="https://github.com/Kaliiiiiiiiii-Vinyzu/patchright-python">**Patchright**</a> - <b>(Open-Source)</b> Playwright-based
- <a href="https://github.com/tinyfish-io/tf-playwright-stealth">**Playwright Stealth**</a> - <b>(Open-Source)</b> Playwright-based
- <a href="https://github.com/CloakHQ/cloakbrowser">**CloakBrowser**</a> - <b>(Open-Source)</b> Playwright-based
- <a href="https://github.com/feder-cr/invisible_playwright">**invisible_playwright**</a> - <b>(Open-Source)</b> Playwright-based, patched Firefox with source-level fingerprint
- <a href="https://github.com/clearcotelabs/clearcote-browser">**Clearcote**</a> - <b>(Open-Source)</b> Playwright-based. Runs the open build without a key; `CLEARCOTE_LICENSE_KEY` switches to the licensed build
- <a href="https://github.com/ProxyShard/ShardBrowser">**ShardBrowser**</a> - <b>(Open-Source launcher)</b> Patched Chromium driven over CDP with Patchright, fingerprint profiles from its bundled library with auto geolocation (timezone, language and location follow the proxy)
- <a href="https://www.selenium.dev">**Selenium**</a> - <b>(Open-Source)</b> Browser automation framework (apparently deprecated, so it is tested without proxies)
- <a href="https://seleniumbase.io/">**Seleniumbase**</a> - <b>(Open-Source)</b> Professional toolkit for web automation activities
- <a href="https://github.com/ultrafunkamsterdam/nodriver">**NoDriver**</a> - <b>(Open-Source)</b> Browser automation framework (supports only SOCKS5 proxies)
- <a href="https://github.com/cdpdriver/zendriver">**ZenDriver**</a> - <b>(Open-Source)</b> NoDriver-based
- <a href="https://github.com/autoscrape-labs/pydoll">**PyDoll**</a> - <b>(Open-Source)</b> Asynchronous browser automation framework using Chrome DevTools Protocol (CDP) directly
- <a href="https://github.com/yinnho/diting">**Diting**</a> - <b>(Open-Source)</b> Single-binary Rust headless browser engine (no Chromium) with built-in stealth fingerprinting and HTTP/CDP API. Build from the public source (`cargo build --release --features stealth,screenshot`) and put `target/release/diting` in `PATH` or set `DITING_BINARY`
- <i>More engines coming soon. What engine should I add next?</i>

## 🔒 **Important: Proxy Requirements**
**Using a clean proxy is essential for accurate benchmark results.**
<details>
<summary>Why Proxies Are Required</summary>

- **IP Reputation**: Your home/datacenter IP may already be flagged by protection systems from previous automation attempts, browser extensions, or security software
- **Clean Testing Environment**: A fresh proxy IP ensures you're testing the browser engine's capabilities, not your IP's reputation
- **Rate Limiting**: Repeated tests from the same IP can trigger rate limiting, affecting bypass success rates
</details>

---

<div align="center">

<a href="https://www.rapidproxy.io/?ref=benchmark">
  <img width="600" height="314" alt="RapidProxy" src="https://github.com/user-attachments/assets/a9b19942-e868-4758-92b0-b7dc7cf0e97b" />
</a>

**RapidProxy — a high-performance proxy provider built for developers working on web scraping, browser automation, multi-account management, and large-scale data collection. 90M+ global residential IPs, native static ISP proxies, smart rotation, stable sessions, high concurrency, and non-expiring residential proxy traffic. Residential proxies start from $0.55/GB — use code `RAPID10` for 10% off.**

🔗 [https://www.rapidproxy.io](https://www.rapidproxy.io/?ref=benchmark)

</div>

---


## 🛠️ Installation

### Quick Start
1. **Clone the repository**
   ```bash
   git clone https://github.com/techinz/browsers-benchmark.git
   cd browsers-benchmark
   ```

2. **Set up Python environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. **Install browser engines**

   **Playwright**
   ```bash
   playwright install
   # On Linux also run:
   playwright install-deps
   ```

   **Camoufox**
   ```bash
   # Windows
   camoufox fetch
   
   # Linux  
   python -m camoufox fetch
   sudo apt install -y libgtk-3-0 libx11-xcb1 libasound2
   ```

   **Patchright**
   ```bash
   patchright install chromium
   ```

   **CloakBrowser** *(optional)*  
   CloakBrowser needs a license key: set `CLOAKBROWSER_LICENSE_KEY` in `.env`

   **AdsPower** *(optional)*  
   1. Download and install [AdsPower](https://www.adspower.com/download) desktop app
   2. Open AdsPower, go to **Settings → API** and enable the local API
   3. Copy your API key and set `ADSPOWER_API_KEY` in `.env`
   4. Keep AdsPower running while the benchmark is active - it manages the browser process

   **Dolphin Anty** *(optional, needs a plan with API access)*  
   1. Download and install [Dolphin Anty](https://dolphin-anty.com/download) and log in
   2. Create an API token in your Dolphin Anty account and set `DOLPHIN_API_TOKEN` in `.env`
   3. Keep Dolphin Anty running while the benchmark is active. Each run creates a `benchmark-...` profile and deletes it afterwards
   4. If Dolphin Anty updates its browser, set `DOLPHIN_BROWSER_VERSION` to the new Chromium major version (the engine tells you when it doesn't match)

   **Multilogin X** *(optional, needs a plan with automation)*  
   1. Install the Multilogin X agent and keep it running (on a Linux server: `mlx` under Xvfb, see their docs)
   2. Create an automation token (Workspace Automation Token in their API) and set `MULTILOGIN_API_TOKEN` in `.env`
   3. Each run starts a quick profile, which Multilogin deletes when it stops

   **GoLogin** *(optional)*  
   1. Create an API token in GoLogin (API & MCP → API) and set `GOLOGIN_API_TOKEN` in `.env`
   2. The SDK downloads the Orbita browser on the first run. Each run creates a `benchmark-...` profile and deletes it afterwards

   **Octo Browser** *(optional, needs a plan with API access)*  
   1. Install [Octo Browser](https://octobrowser.net) and log in (on a server it can run with `OCTO_HEADLESS=1`, see their docs)
   2. Set `OCTO_LOCAL_API_URL` in `.env` if the Local API isn't at `http://localhost:58888`
   3. Each run starts a one-time profile, which Octo deletes when it stops

   **Surfsky** *(optional, cloud)*  
   Set `SURFSKY_API_TOKEN` and `SURFSKY_API_BASE_URL` (the API host of a region, from the Surfsky dashboard) in `.env`

   **Kameleo** *(optional, works on the free plan)*  
   1. Run the Kameleo app, or its Docker image: `docker run --shm-size=2g -p 5050:5050 -e PAT=<your personal access token> kameleo/kameleo-app:latest`
   2. Set `KAMELEO_BASE_URL` in `.env` if the Local API isn't at `http://localhost:5050`
   3. Each run creates a `benchmark-...` profile and deletes it afterwards

4. **Configure settings**
   ```bash
   cp .env.example .env
   # Edit .env with your proxy settings if needed
   ```

5. **Configure proxies**
   1. Create a file named `proxies.txt` in the `documents` directory.
   2. Add your proxy URLs in format `http://username:password@proxy_host:port` or `http://proxy_host:port`.  
      ❗️ IMPORTANT (1): Number of proxies has to be not less than number of engines you want to test.  
      ❗️ IMPORTANT (2): Some engines support different proxy protocols - for example, Playwright supports only HTTP and HTTPS, but NoDriver supports only SOCKS5.  
         This implies that you have to add multiple proxy protocols to the `proxies.txt` file or exclude some engines from the test.  
         At the moment you need all HTTP/HTTPS proxies and at least 1 SOCKS5 for NoDriver. Also, the benchmark will show you what proxy protocols are missing.  
      ❗️ IMPORTANT (3): Selenium won't use any proxies.  

   Example `proxies.txt` content (each line is a separate proxy):
   ```
   http://proxy1.example.com:8080
   http://proxy2.example.com:8080
   http://username:password@proxy3.example.com:8080
   http://username:password@proxy4.example.com:8080
   socks5://username:password@proxy5.example.com:8080
   ```

6. **Run benchmark**
   ```bash
   python main.py
   ```

<details>
<summary><b>⚙️ Configuration (.env)</b></summary>

### Environment Variables (.env)
```bash
# Proxy Configuration (highly recommended to enable)
PROXY_ENABLED=true
PROXY_FILE_PATH=documents/proxies.txt
PROXY_MAX_RETRIES=3

# Performance Settings
PAGE_LOAD_TIMEOUT_S=90
PAGE_STABILIZATION_DELAY_S=5
MAX_RETRIES=3

# AdsPower (optional — only needed if running the adspower engine)
# Get your API key from AdsPower desktop app: Settings → API
ADSPOWER_API_KEY=your_api_key_here
ADSPOWER_BASE_URL=http://local.adspower.net:50325
ADSPOWER_GROUP_ID=

# Dolphin Anty (optional — only needed if running the dolphin_anty engines)
DOLPHIN_API_TOKEN=your_api_token_here
DOLPHIN_LOCAL_API_URL=http://localhost:3001
DOLPHIN_BROWSER_VERSION=158

# GoLogin (optional — only needed if running the gologin engines)
GOLOGIN_API_TOKEN=

# Octo Browser (optional — only needed if running the octo_browser engines)
OCTO_LOCAL_API_URL=http://localhost:58888

# Surfsky (optional — only needed if running the surfsky engine)
SURFSKY_API_TOKEN=
SURFSKY_API_BASE_URL=

# CloakBrowser (optional — only needed if running the cloakbrowser engines)
CLOAKBROWSER_LICENSE_KEY=

# Kameleo (optional — only needed if running the kameleo engines)
KAMELEO_BASE_URL=http://localhost:5050

# Multilogin X (optional — only needed if running the multilogin engines)
MULTILOGIN_API_TOKEN=
MULTILOGIN_LAUNCHER_URL=https://launcher.mlx.yt:45001
```
</details>

## 📈 Output & Reports

The benchmark generates reports in the `results/` directory:

- **`summary.md`** - Human-readable markdown report
- **`benchmark_results.json`** - Raw data for further analysis  
- **`media/`** - Generated visualizations and screenshots
  - `bypass_dashboard.png` - Multi-metric dashboard
  - `recaptcha_scores.png` - reCAPTCHA performance chart
  - `detection_tests.png` - Bot detection test verdicts for every engine
  - `screenshots` - Screenshots of all tested targets

Your machine's real IP is detected at startup and saved as `REAL_IP` in the results and on screenshots (page text is masked right before each screenshot), so reports can be shared safely. Text inside cross-origin iframes can't be masked.

<details>
<summary><b>🏗️ Architecture and adding targets, tests or engines</b></summary>

## 🏗️ Architecture

The codebase follows a modular architecture for extensibility:

```
├── config/           # Configuration management
├── engines/          # Browser engine implementations  
├── utils/
│   ├── targets/      # Test target definitions
│   ├── report/       # Report generation system
│   ├── logging/      # Structured logging
│   └── ...
└── results/          # Output directory
```

### Adding New Targets
1. Modify `config/benchmark_targets.py` to add custom test targets:

    ```python
    Target(
        name="custom_site",
        url="https://example.com",
        check_function="check_custom_bypass",
        description="Custom site protection test"
    )
    ```
   Set `attempts=3` if the site's blocks vary between sessions: the target is then also tested in two fresh sessions (new profile and proxy session each) and counts as bypassed if most of them pass.
2. Create a check function for the target in `utils/targets/check_bypass`, for example in a file named `custom_bypass.py`:
    ```python
    from engines.base import BrowserEngine

    async def check_custom_bypass(engine: BrowserEngine) -> bool:
        element_found, element_html = await engine.locator('//div[@class="captcha"]')

        return not element_found # no captcha found - success!
    ```
3. Add it to the checkers mapping in `config/benchmark_targets.py`'s `BypassTargetsSettings`:
    ```python
    checkers: Dict[str, Callable] = Field(
        default_factory=lambda: {
            "check_cloudflare_bypass": check_cloudflare_bypass,
            "check_datadome_bypass": check_datadome_bypass,
            ...
            "check_custom_bypass": check_custom_bypass,
        }
    )
    ```

### Adding New Bot Detection Tests
1. Create a check function in `utils/targets/detection` that reads the site's own verdict and returns it with `detection()`:
    ```python
    from engines.base import BrowserEngine
    from utils.targets.detection.page import BOT, HUMAN, SUSPICIOUS, detection, wait_for

    RESULT_SCRIPT = "const el = document.querySelector('#score'); return JSON.stringify(el ? parseInt(el.textContent) : null);"

    async def check_custom_detection(engine: BrowserEngine) -> dict:
        score = await wait_for(engine, RESULT_SCRIPT, timeout_s=45)
        if score is None:
            raise Exception("Result not found")

        verdict = HUMAN if score < 30 else SUSPICIOUS if score < 70 else BOT
        return detection(verdict, f"bot score {score}", risk=score, score=score)
    ```
2. Add a `Target` and the function to `DetectionTargetsSettings` in `config/benchmark_targets.py`.

### Adding New Engines
1. Extend the `BrowserEngine` base class:

   ```python  
   class CustomEngine(BrowserEngine):
       async def start(self) -> None:
           # Initialize browser
           
       async def navigate(self, url: str) -> Dict[str, Any]:
           # Navigation logic
   ```
   
   Or, if Playwright-based, extend `PlaywrightBase` base class:
   ```python  
   class CustomPlaywrightBasedEngine(PlaywrightBase):
       ...
   ```
   
    Or, if Selenium-based, extend `SeleniumBase` base class:
   ```python  
   class CustomSeleniumBasedEngine(SeleniumBase):
       ...
   ```
   
2. Add it to the engines mapping in `config/engines.py`'s `EnginesSettings`:
    ```python
    base_engines = [
            {
                "class": PlaywrightEngine,
                "params": {"headless": True, "name": "playwright-chrome_headless", "browser_type": "chromium"}
            },
            ...
            {
                "class": CustomEngine,
                "params": {"headless": True, "name": "custom_engine", "browser_type": "chromium"}
            }
   ]
    ```
</details>

## 🔧 Platform-Specific Notes
### Troubleshooting

**Common Issues:**
- **Detection failures**: Verify proxy configuration and target accessibility

## 🤝 Contributing

Contributions are welcome! Areas where help is needed:
- **New Protection Systems**: Add support for additional bot detection services
- **Browser Engines**: Implement support for new automation frameworks (e.g. Selenium-based)
- **Analysis Tools**: Enhance reporting and visualization

## 📝 License
This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## ⚠️ Disclaimer
This tool is designed for educational and research purposes. Users are responsible for ensuring compliance with website terms of service and applicable laws. The authors and contributors do not encourage or endorse any malicious use of this software.