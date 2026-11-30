import json
import os

from config.settings import settings
from utils.dataclasses import BenchmarkResults
from utils.real_ip import is_proxy_ip, mask_proxy_ips, mask_real_ip


def create_directory_structure(timestamp: str) -> tuple[str, str, str]:
    """
    Create the necessary directory structure for results

    :param timestamp: Timestamp to create unique directory names
    :return: Tuple containing paths to result directory, media directory, and screenshots directory
    """

    result_path = os.path.join(settings.paths.results_path, timestamp)
    media_path = os.path.join(result_path, settings.paths.media_dir)
    screenshots_path = os.path.join(media_path, settings.paths.screenshots_dir)

    directories = [
        settings.paths.results_path,
        result_path,
        media_path,
        screenshots_path,
        settings.paths.binaries_path,
        settings.paths.profiles_path
    ]

    for directory in directories:
        os.makedirs(directory, exist_ok=True)

    return result_path, media_path, screenshots_path


def save_results(results: BenchmarkResults, result_path: str) -> str:
    """
    Save benchmark results to JSON file (appending to existing results if file already exists)

    :param results: BenchmarkResults dataclass containing the benchmark data
    :param result_path: Path to save the results file
    """

    results_file = os.path.join(result_path, f"benchmark_results.json")

    # Convert dataclasses to dict for JSON serialization
    results_dict = {
        "engine": results.engine,
        "timestamp": results.timestamp,
        "bypass_targets_results": [
            {
                "target": r.target,
                "url": r.url,
                "bypass": r.bypass,
                "attempts": r.attempts,
                "error": r.error,
                "load_time_ms": r.performance.load_time_ms,
                "memory_mb": r.performance.memory_mb,
                "cpu_percent": r.performance.cpu_percent
            } for r in results.bypass_targets_results
        ],
        "browser_data_targets_results": [
            {
                "target": r.target,
                "url": r.url,
                "error": r.error,
                "creepjs_webrtc_ip": r.creepjs_webrtc_ip,
                "recaptcha_score": r.recaptcha_score,
                "ip": r.ip
            } for r in results.browser_data_targets_results
        ],
        "detection_targets_results": [
            {
                "target": r.target,
                "url": r.url,
                "verdict": r.verdict,
                "summary": r.summary,
                "risk": r.risk,
                "error": r.error,
                "details": r.details
            } for r in results.detection_targets_results
        ],
        "average_memory_mb": results.average_memory_mb,
        "average_cpu_percent": results.average_cpu_percent,
        "bypass_rate": results.bypass_rate,
        "error": results.error
    }

    existing_results = []
    if os.path.exists(results_file):
        try:
            with open(results_file, "r") as f:
                existing_results = json.load(f)
        except (json.JSONDecodeError, FileNotFoundError):
            existing_results = []

    # delete old results for this engine if they exist
    existing_results = [r for r in existing_results if r.get("engine") != results.engine]

    all_results = existing_results + [results_dict]

    # IPs are stored as placeholders: the machine's real IP (WebRTC leaks, no-proxy engines) and proxy exits
    proxy_ips = {ip for r in results.browser_data_targets_results for ip in (r.ip, r.creepjs_webrtc_ip)
                 if is_proxy_ip(ip)}
    with open(results_file, "w") as f:
        f.write(mask_proxy_ips(mask_real_ip(json.dumps(all_results, indent=2)), proxy_ips))

    return results_file
