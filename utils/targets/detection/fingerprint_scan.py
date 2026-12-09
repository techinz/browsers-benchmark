import re

from engines.base import BrowserEngine
from utils.targets.detection.page import BOT, HUMAN, SUSPICIOUS, detection, wait_for

RESULT_SCRIPT = """
const text = document.body ? document.body.innerText : '';
const start = text.search(/Bot score\\s*\\n\\s*\\d+\\s*\\n?\\s*\\/\\s*100/);
const end = text.indexOf('Fingerprint parts', start);
return JSON.stringify(start >= 0 && end > start ? text.slice(start, end) : null);
"""


async def check_fingerprint_scan(engine: BrowserEngine) -> dict:
    """
    Fingerprint-Scan - bot score 0-100 split into categories rated LOW, MEDIUM or HIGH

    :param engine: BrowserEngine instance
    """

    result = await wait_for(engine, RESULT_SCRIPT, timeout_s=120)
    if not result:
        raise Exception("Fingerprint-Scan result not found")

    score = int(re.search(r"Bot score\s*(\d+)", result).group(1))
    categories = {}
    for name, points, level in re.findall(r"\n([^\n+]+?)\s*\n(?:\s*(\+\d+)\s*\n)?\s*(Low|Medium|High)\b", result, re.I):
        categories[name.strip()] = f"{level.upper()} {points}" if points else level.upper()
    if not categories:
        raise Exception("Fingerprint-Scan categories not found")

    levels = " ".join(categories.values())
    verdict = BOT if "HIGH" in levels else SUSPICIOUS if "MEDIUM" in levels else HUMAN

    return detection(verdict, f"bot score {score}", risk=score, score=score, categories=categories)
