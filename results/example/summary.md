# Browser Benchmark Results Summary

*Generated on: 2026-12-10 13:59*

## Overall Ranking

Overall score is the average of the bypass rate and 100 minus the detection risk (see Bot Detection Tests), both weighted equally.

| Engine | Overall score | Bypass Rate (%) | Detected by | Detection risk |
|-----------------|--------------:|----------------:|------------:|---------------:|
| invisible-playwright | 90.9 | 81.8 | 0/9 | 0 |
| invisible-playwright_headless | 90.1 | 81.8 | 0/9 | 2 |
| camoufox | 88.2 | 81.8 | 0/9 | 5 |
| camoufox_headless | 83.6 | 72.7 | 0/9 | 6 |
| adspower_headless | 81.2 | 81.8 | 0/9 | 19 |
| clearcote | 80.3 | 72.7 | 0/9 | 12 |
| cloakbrowser | 79.9 | 72.7 | 1/9 | 13 |
| dolphin_anty | 78.0 | 72.7 | 0/9 | 17 |
| shardbrowser_headless | 76.3 | 63.6 | 0/9 | 11 |
| clearcote_headless | 75.8 | 63.6 | 0/9 | 12 |
| multilogin_mimic | 75.7 | 63.6 | 0/9 | 12 |
| cloakbrowser_headless | 75.4 | 63.6 | 1/9 | 13 |
| surfsky | 73.9 | 63.6 | 1/9 | 16 |
| adspower | 73.7 | 63.6 | 0/9 | 16 |
| shardbrowser | 71.5 | 54.5 | 0/9 | 12 |
| multilogin_mimic_headless | 70.4 | 54.5 | 0/9 | 14 |
| kameleo_chroma_headless | 69.5 | 54.5 | 0/9 | 16 |
| dolphin_anty_headless | 67.7 | 54.5 | 0/9 | 19 |
| kameleo_chroma | 67.3 | 63.6 | 1/9 | 29 |
| zendriver-chrome | 63.1 | 54.5 | 1/9 | 28 |
| patchright | 61.9 | 54.5 | 2/9 | 31 |
| pydoll-chrome | 61.9 | 54.5 | 2/9 | 31 |
| nodriver-chrome | 57.4 | 45.5 | 2/9 | 31 |
| seleniumbase-cdp-chrome | 54.0 | 36.4 | 1/9 | 28 |
| zendriver-chrome_headless | 51.2 | 54.5 | 5/9 | 52 |
| selenium-chrome__no_proxy | 45.9 | 63.6 | 6/9 | 72 |
| tf-playwright-stealth-chromium | 40.4 | 36.4 | 5/9 | 56 |
| tf-playwright-stealth-chromium_headless | 35.9 | 27.3 | 5/9 | 56 |
| playwright-firefox_headless | 34.5 | 54.5 | 9/9 | 86 |
| playwright-firefox | 29.9 | 45.5 | 9/9 | 86 |
| playwright-chrome | 24.7 | 36.4 | 8/9 | 87 |
| tf-playwright-stealth-firefox | 24.3 | 36.4 | 8/9 | 88 |
| tf-playwright-stealth-firefox_headless | 24.3 | 36.4 | 8/9 | 88 |
| patchright_headless | 9.6 | 9.1 | 8/9 | 90 |
| nodriver-chrome_headless | 5.1 | 0.0 | 8/9 | 90 |
| pydoll-chrome_headless | 5.1 | 0.0 | 8/9 | 90 |
| playwright-chrome_headless | 4.6 | 9.1 | 9/9 | 100 |
| selenium-chrome_headless__no_proxy | 3.4 | 0.0 | 9/9 | 93 |


## Bot Detection Tests

✅ looks human · ⚠️ suspicious · ❌ detected as bot · ❔ test didn't finish (not counted)

Risk (0 - human, 100 - bot) is the average over the tests: the site's own score where it has one (CleanTalk: 100 - Human Score, APIVoid: risk score, CreepJS: headless/stealth %, Fingerprint-Scan: bot score), otherwise its verdict (✅ 0, ⚠️ 50, ❌ 100). Engines are sorted by it.

| Engine | cleantalk | scrapfly | browserscan | apivoid | pixelscan | sannysoft | creepjs_headless | deviceandbrowserinfo | fingerprint_scan | Detected by | Risk |
|-----------------|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|------------:|-----:|
| invisible-playwright | ✅ score 100 | ✅ 14/14 safe | ✅ 17/17 normal | ✅ risk 0 | ✅ 69/69 clear | ✅ 30/30 passed | ✅ headless 0%, stealth 0% | ✅ human | ✅ bot score 0 | 0/9 | 0 |
| invisible-playwright_headless | ✅ score 100 | ✅ 14/14 safe | ✅ 17/17 normal | ✅ risk 0 | ✅ 69/69 clear | ✅ 30/30 passed | ✅ headless 0%, stealth 0% | ✅ human | ⚠️ bot score 15 | 0/9 | 2 |
| camoufox | ✅ score 100 | ✅ 14/14 safe | ✅ 17/17 normal | ✅ risk 28 | ✅ 68/68 clear | ✅ 30/30 passed | ✅ headless 0%, stealth 0% | ✅ human | ⚠️ bot score 20 | 0/9 | 5 |
| camoufox_headless | ✅ score 100 | ✅ 14/14 safe | ✅ 17/17 normal | ✅ risk 30 | ✅ 68/68 clear | ✅ 30/30 passed | ✅ headless 0%, stealth 0% | ✅ human | ⚠️ bot score 20 | 0/9 | 6 |
| shardbrowser_headless | ✅ score 100 | ⚠️ 1 suspicious | ✅ 17/17 normal | ✅ risk 23 | ✅ 90/90 clear | ✅ 31/31 passed | ✅ headless 0%, stealth 0% | ✅ human | ⚠️ bot score 26 | 0/9 | 11 |
| shardbrowser | ✅ score 100 | ⚠️ 1 suspicious | ✅ 17/17 normal | ✅ risk 23 | ✅ 90/90 clear | ✅ 31/31 passed | ✅ headless 0%, stealth 0% | ✅ human | ⚠️ bot score 31 | 0/9 | 12 |
| clearcote | ✅ score 100 | ⚠️ 1 suspicious | ✅ 17/17 normal | ✅ risk 33 | ✅ 101/101 clear | ✅ 11/11 passed | ✅ headless 0%, stealth 0% | ✅ human | ⚠️ bot score 26 | 0/9 | 12 |
| clearcote_headless | ✅ score 100 | ⚠️ 1 suspicious | ✅ 17/17 normal | ✅ risk 33 | ✅ 101/101 clear | ✅ 31/31 passed | ✅ headless 0%, stealth 0% | ✅ human | ⚠️ bot score 26 | 0/9 | 12 |
| multilogin_mimic | ✅ score 100 | ⚠️ 1 suspicious | ✅ 17/17 normal | ✅ risk 20 | ✅ 90/90 clear | ✅ 31/31 passed | ✅ headless 0%, stealth 0% | ✅ human | ⚠️ bot score 41 | 0/9 | 12 |
| cloakbrowser_headless | ✅ score 100 | ⚠️ 1 suspicious | ✅ 17/17 normal | ✅ risk 5 | ✅ 93/93 clear | ✅ 31/31 passed | ✅ headless 0%, stealth 0% | ✅ human | ❌ bot score 60 | 1/9 | 13 |
| cloakbrowser | ✅ score 100 | ⚠️ 1 suspicious | ✅ 17/17 normal | ✅ risk 0 | ✅ 93/93 clear | ✅ 31/31 passed | ✅ headless 0%, stealth 0% | ✅ human | ❌ bot score 66 | 1/9 | 13 |
| multilogin_mimic_headless | ✅ score 100 | ⚠️ 1 suspicious | ✅ 17/17 normal | ✅ risk 25 | ✅ 90/90 clear | ✅ 31/31 passed | ✅ headless 0%, stealth 0% | ✅ human | ⚠️ bot score 49 | 0/9 | 14 |
| kameleo_chroma_headless | ✅ score 100 | ⚠️ 1 suspicious | ✅ 17/17 normal | ⚠️ risk 38 | ✅ 101/101 clear | ✅ 31/31 passed | ✅ headless 0%, stealth 0% | ✅ human | ⚠️ bot score 52 | 0/9 | 16 |
| surfsky | ✅ score 100 | ⚠️ 1 suspicious | ✅ 17/17 normal | ✅ risk 25 | ✅ 94/94 clear | ✅ 31/31 passed | ✅ headless 0%, stealth 0% | ✅ human | ❌ bot score 67 | 1/9 | 16 |
| adspower | ✅ score 100 | ⚠️ 1 suspicious | ✅ 17/17 normal | ✅ risk 33 | ✅ 102/102 clear | ✅ 31/31 passed | ✅ headless 0%, stealth 0% | ✅ human | ⚠️ bot score 64 | 0/9 | 16 |
| dolphin_anty | ✅ score 100 | ⚠️ 1 suspicious | ✅ 17/17 normal | ✅ risk 28 | ✅ 90/90 clear | ✅ 31/31 passed | ✅ headless 0%, stealth 0% | ✅ human | ⚠️ bot score 72 | 0/9 | 17 |
| dolphin_anty_headless | ✅ score 100 | ⚠️ 1 suspicious | ✅ 17/17 normal | ✅ risk 33 | ✅ 90/90 clear | ✅ 31/31 passed | ✅ headless 0%, stealth 0% | ✅ human | ⚠️ bot score 90 | 0/9 | 19 |
| adspower_headless | ✅ score 100 | ⚠️ 1 suspicious | ✅ 17/17 normal | ⚠️ risk 43 | ✅ 102/102 clear | ✅ 31/31 passed | ✅ headless 0%, stealth 0% | ✅ human | ⚠️ bot score 82 | 0/9 | 19 |
| seleniumbase-cdp-chrome | ✅ score 100 | ⚠️ 1 suspicious | ✅ 17/17 normal | ✅ risk 21 | ✅ 90/90 clear | ❌ 2 failed | ✅ headless 0%, stealth 0% | ✅ human | ⚠️ bot score 84 | 1/9 | 28 |
| zendriver-chrome | ✅ score 100 | ⚠️ 1 suspicious | ✅ 17/17 normal | ✅ risk 21 | ✅ 90/90 clear | ❌ 2 failed | ✅ headless 0%, stealth 0% | ✅ human | ⚠️ bot score 84 | 1/9 | 28 |
| kameleo_chroma | ✅ score 100 | ⚠️ 1 suspicious | ✅ 17/17 normal | ✅ risk 33 | ❌ 1 not clear | ✅ 31/31 passed | ✅ headless 0%, stealth 0% | ✅ human | ⚠️ bot score 79 | 1/9 | 29 |
| nodriver-chrome | ✅ score 100 | ⚠️ 1 suspicious | ✅ 17/17 normal | ✅ risk 26 | ✅ 90/90 clear | ❌ 2 failed | ✅ headless 0%, stealth 0% | ✅ human | ❌ bot score 100 | 2/9 | 31 |
| patchright | ✅ score 100 | ⚠️ 1 suspicious | ✅ 17/17 normal | ✅ risk 26 | ✅ 90/90 clear | ❌ 2 failed | ✅ headless 0%, stealth 0% | ✅ human | ❌ bot score 100 | 2/9 | 31 |
| pydoll-chrome | ✅ score 100 | ⚠️ 1 suspicious | ✅ 17/17 normal | ✅ risk 26 | ✅ 90/90 clear | ❌ 2 failed | ✅ headless 0%, stealth 0% | ✅ human | ❌ bot score 100 | 2/9 | 31 |
| zendriver-chrome_headless | ✅ score 84 | ⚠️ 1 suspicious | ✅ 17/17 normal | ❌ risk 70 | ✅ 90/90 clear | ❌ 1 failed | ❌ headless 33%, stealth 0% | ❌ bot, 1 signal | ❌ bot score 100 | 5/9 | 52 |
| tf-playwright-stealth-chromium | ✅ score 100 | ✅ 14/14 safe | ❌ robot | ❌ risk 100 | ❌ 3 not clear | ✅ 31/31 passed | ✅ headless 0%, stealth 0% | ❌ bot, 4 signals | ❌ bot score 100 | 5/9 | 56 |
| tf-playwright-stealth-chromium_headless | ✅ score 100 | ✅ 14/14 safe | ❌ robot | ❌ risk 100 | ❌ 3 not clear | ✅ 31/31 passed | ✅ headless 0%, stealth 0% | ❌ bot, 3 signals | ❌ bot score 100 | 5/9 | 56 |
| selenium-chrome__no_proxy | ⚠️ score 70 | ⚠️ 1 suspicious | ❌ robot, Selenium | ❌ risk 66 | ❌ 1 not clear | ❌ 2 failed | ✅ headless 0%, stealth 0% | ❌ bot, 2 signals | ❌ bot score 100 | 6/9 | 72 |
| playwright-firefox | ❌ score 41 | ❌ 1 detected | ❌ robot, WebDriver | ❌ risk 78 | ❌ 2 not clear | ❌ 3 failed | ❌ headless 33%, stealth 0% | ❌ bot, 2 signals | ❌ bot score 100 | 9/9 | 86 |
| playwright-firefox_headless | ❌ score 41 | ❌ 1 detected | ❌ robot, WebDriver | ❌ risk 78 | ❌ 2 not clear | ❌ 3 failed | ❌ headless 33%, stealth 0% | ❌ bot, 2 signals | ❌ bot score 100 | 9/9 | 86 |
| playwright-chrome | ⚠️ score 50 | ❌ 1 detected | ❌ robot, WebDriver | ❌ risk 100 | ❌ 2 not clear | ❌ 2 failed | ❌ headless 33%, stealth 0% | ❌ bot, 5 signals | ❌ bot score 100 | 8/9 | 87 |
| tf-playwright-stealth-firefox | ⚠️ score 50 | ❌ 1 detected | ❌ robot, WebDriver | ❌ risk 100 | ❌ 3 not clear | ❌ 4 failed | ❌ headless 33%, stealth 40% | ❌ bot, 3 signals | ❌ bot score 100 | 8/9 | 88 |
| tf-playwright-stealth-firefox_headless | ⚠️ score 50 | ❌ 1 detected | ❌ robot, WebDriver | ❌ risk 100 | ❌ 3 not clear | ❌ 4 failed | ❌ headless 33%, stealth 40% | ❌ bot, 3 signals | ❌ bot score 100 | 8/9 | 88 |
| nodriver-chrome_headless | ⚠️ score 58 | ❌ 1 detected | ❌ robot | ❌ blocked (403) | ❌ 2 not clear | ❌ 4 failed | ❌ headless 67%, stealth 0% | ❌ bot, 2 signals | ❌ bot score 100 | 8/9 | 90 |
| patchright_headless | ⚠️ score 58 | ❌ 1 detected | ❌ robot | ❌ blocked (403) | ❌ 2 not clear | ❌ 4 failed | ❌ headless 67%, stealth 0% | ❌ bot, 2 signals | ❌ bot score 100 | 8/9 | 90 |
| pydoll-chrome_headless | ⚠️ score 58 | ❌ 1 detected | ❌ robot | ❌ blocked (403) | ❌ 2 not clear | ❌ 4 failed | ❌ headless 67%, stealth 0% | ❌ bot, 2 signals | ❌ bot score 100 | 8/9 | 90 |
| selenium-chrome_headless__no_proxy | ❌ score 28 | ❌ 1 detected | ❌ robot, Selenium | ❌ blocked (403) | ❌ 3 not clear | ❌ 4 failed | ❌ headless 67%, stealth 0% | ❌ bot, 4 signals | ❌ bot score 100 | 9/9 | 93 |
| playwright-chrome_headless | ❌ score 1 | ❌ 2 detected | ❌ robot, WebDriver | ❌ blocked (403) | ❌ 6 not clear | ❌ 12 failed | ❌ headless 100%, stealth 0% | ❌ bot, 7 signals | ❌ bot score 100 | 9/9 | 100 |


## Resource Usage Comparison

| Engine | Memory Usage (MB) | CPU Usage (%) |
|-----------------|------------------:|--------------:|
| surfsky | 0.0 | 0.0 |
| kameleo_chroma_headless | 144.0 | 1.9 |
| dolphin_anty | 163.0 | 4.7 |
| adspower_headless | 166.0 | 4.4 |
| kameleo_chroma | 166.0 | 3.0 |
| dolphin_anty_headless | 169.0 | 4.6 |
| multilogin_mimic_headless | 171.0 | 4.6 |
| multilogin_mimic | 174.0 | 4.7 |
| adspower | 180.0 | 4.4 |
| playwright-chrome_headless | 576.0 | 3.5 |
| tf-playwright-stealth-chromium_headless | 585.0 | 5.9 |
| shardbrowser_headless | 627.0 | 17.0 |
| playwright-firefox | 883.0 | 20.6 |
| playwright-firefox_headless | 905.0 | 23.2 |
| selenium-chrome_headless__no_proxy | 1004.0 | 2.9 |
| pydoll-chrome_headless | 1004.0 | 5.7 |
| cloakbrowser_headless | 1032.0 | 25.5 |
| playwright-chrome | 1066.0 | 14.6 |
| zendriver-chrome_headless | 1147.0 | 16.0 |
| selenium-chrome__no_proxy | 1148.0 | 16.6 |
| camoufox | 1152.0 | 41.9 |
| camoufox_headless | 1157.0 | 40.2 |
| cloakbrowser | 1187.0 | 30.1 |
| pydoll-chrome | 1196.0 | 17.6 |
| zendriver-chrome | 1210.0 | 24.0 |
| clearcote | 1239.0 | 62.7 |
| seleniumbase-cdp-chrome | 1242.0 | 20.8 |
| invisible-playwright | 1251.0 | 49.5 |
| clearcote_headless | 1270.0 | 76.2 |
| invisible-playwright_headless | 1305.0 | 65.7 |
| nodriver-chrome_headless | 1318.0 | 4.9 |
| tf-playwright-stealth-chromium | 1336.0 | 14.9 |
| tf-playwright-stealth-firefox_headless | 1387.0 | 45.4 |
| tf-playwright-stealth-firefox | 1433.0 | 52.6 |
| nodriver-chrome | 1469.0 | 17.8 |
| shardbrowser | 1485.0 | 24.7 |
| patchright_headless | 1518.0 | 8.7 |
| patchright | 1724.0 | 18.6 |


## Recaptcha Scores

| Engine | Recaptcha Score (0-1) |
|-----------------|--------------------:|
| adspower | 0.90 |
| adspower_headless | 0.90 |
| camoufox | 0.90 |
| camoufox_headless | 0.90 |
| clearcote | 0.90 |
| clearcote_headless | 0.90 |
| cloakbrowser | 0.90 |
| cloakbrowser_headless | 0.90 |
| dolphin_anty | 0.90 |
| dolphin_anty_headless | 0.90 |
| invisible-playwright | 0.90 |
| invisible-playwright_headless | 0.90 |
| kameleo_chroma | 0.90 |
| kameleo_chroma_headless | 0.90 |
| multilogin_mimic | 0.90 |
| multilogin_mimic_headless | 0.90 |
| nodriver-chrome | 0.90 |
| nodriver-chrome_headless | 0.90 |
| patchright | 0.90 |
| patchright_headless | 0.90 |
| playwright-chrome | 0.90 |
| playwright-chrome_headless | 0.90 |
| playwright-firefox | 0.90 |
| playwright-firefox_headless | 0.90 |
| pydoll-chrome | 0.90 |
| pydoll-chrome_headless | 0.90 |
| selenium-chrome__no_proxy | 0.90 |
| selenium-chrome_headless__no_proxy | 0.90 |
| seleniumbase-cdp-chrome | 0.90 |
| shardbrowser | 0.90 |
| shardbrowser_headless | 0.90 |
| surfsky | 0.90 |
| tf-playwright-stealth-chromium | 0.90 |
| tf-playwright-stealth-chromium_headless | 0.90 |
| tf-playwright-stealth-firefox | 0.90 |
| tf-playwright-stealth-firefox_headless | 0.90 |
| zendriver-chrome | 0.90 |
| zendriver-chrome_headless | 0.90 |


## WebRTC IP (CreepJS)

| Engine | WebRTC IP |
|-----------------|----------:|
| adspower | PROXY_IP |
| adspower_headless | PROXY_IP |
| camoufox | PROXY_IP |
| camoufox_headless | PROXY_IP |
| clearcote | PROXY_IP |
| clearcote_headless | PROXY_IP |
| cloakbrowser | PROXY_IP |
| cloakbrowser_headless | PROXY_IP |
| dolphin_anty | PROXY_IP |
| dolphin_anty_headless | PROXY_IP |
| invisible-playwright | Not detected |
| invisible-playwright_headless | Not detected |
| kameleo_chroma | PROXY_IP |
| kameleo_chroma_headless | PROXY_IP |
| multilogin_mimic | PROXY_IP |
| multilogin_mimic_headless | PROXY_IP |
| nodriver-chrome | REAL_IP |
| nodriver-chrome_headless | REAL_IP |
| patchright | REAL_IP |
| patchright_headless | REAL_IP |
| playwright-chrome | REAL_IP |
| playwright-chrome_headless | REAL_IP |
| playwright-firefox | REAL_IP |
| playwright-firefox_headless | REAL_IP |
| pydoll-chrome | REAL_IP |
| pydoll-chrome_headless | REAL_IP |
| selenium-chrome__no_proxy | REAL_IP |
| selenium-chrome_headless__no_proxy | REAL_IP |
| seleniumbase-cdp-chrome | Not detected |
| shardbrowser | Not detected |
| shardbrowser_headless | Not detected |
| surfsky | PROXY_IP |
| tf-playwright-stealth-chromium | REAL_IP |
| tf-playwright-stealth-chromium_headless | REAL_IP |
| tf-playwright-stealth-firefox | REAL_IP |
| tf-playwright-stealth-firefox_headless | REAL_IP |
| zendriver-chrome | Not detected |
| zendriver-chrome_headless | Not detected |


## IP (Ipify) 

| Engine | IP |
|-----------------|----------:|
| adspower | PROXY_IP |
| adspower_headless | PROXY_IP |
| camoufox | PROXY_IP |
| camoufox_headless | PROXY_IP |
| clearcote | PROXY_IP |
| clearcote_headless | PROXY_IP |
| cloakbrowser | PROXY_IP |
| cloakbrowser_headless | PROXY_IP |
| dolphin_anty | PROXY_IP |
| dolphin_anty_headless | PROXY_IP |
| invisible-playwright | PROXY_IP |
| invisible-playwright_headless | PROXY_IP |
| kameleo_chroma | PROXY_IP |
| kameleo_chroma_headless | PROXY_IP |
| multilogin_mimic | PROXY_IP |
| multilogin_mimic_headless | PROXY_IP |
| nodriver-chrome | PROXY_IP |
| nodriver-chrome_headless | PROXY_IP |
| patchright | PROXY_IP |
| patchright_headless | PROXY_IP |
| playwright-chrome | PROXY_IP |
| playwright-chrome_headless | PROXY_IP |
| playwright-firefox | PROXY_IP |
| playwright-firefox_headless | PROXY_IP |
| pydoll-chrome | PROXY_IP |
| pydoll-chrome_headless | PROXY_IP |
| selenium-chrome__no_proxy | REAL_IP |
| selenium-chrome_headless__no_proxy | REAL_IP |
| seleniumbase-cdp-chrome | PROXY_IP |
| shardbrowser | PROXY_IP |
| shardbrowser_headless | PROXY_IP |
| surfsky | PROXY_IP |
| tf-playwright-stealth-chromium | PROXY_IP |
| tf-playwright-stealth-chromium_headless | PROXY_IP |
| tf-playwright-stealth-firefox | PROXY_IP |
| tf-playwright-stealth-firefox_headless | PROXY_IP |
| zendriver-chrome | PROXY_IP |
| zendriver-chrome_headless | PROXY_IP |


## Visual Dashboard

![Bypass Dashboard](media/bypass_dashboard.png)

## Recaptcha Score Visualization

![Recaptcha Scores](media/recaptcha_scores.png)

## Bot Detection Visualization

![Bot Detection Tests](media/detection_tests.png)

