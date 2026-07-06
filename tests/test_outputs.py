import json
import re
from collections import Counter
from pathlib import Path

LOG_PATH = Path("/app/access.log")
REPORT_PATH = Path("/app/report.json")


def _expected_stats():
    """Re-derive ground truth from /app/access.log at test time (never hardcoded)."""
    paths, ips, total = Counter(), set(), 0
    with open(LOG_PATH) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            total += 1
            ips.add(line.split()[0])
            m = re.search(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ', line)
            if m:
                paths[m.group(1)] += 1
    return {
        "total_requests": total,
        "unique_ips": len(ips),
        "top_path": paths.most_common(1)[0][0],
    }


def _load_report():
    assert REPORT_PATH.exists(), "no /app/report.json found"
    return json.loads(REPORT_PATH.read_text())


def test_report_is_valid_json():
    """Criterion 1: /app/report.json exists and is valid JSON."""
    assert REPORT_PATH.exists(), "no /app/report.json found"
    data = json.loads(REPORT_PATH.read_text())
    assert isinstance(data, dict), "report.json must contain a JSON object"


def test_total_requests_matches_log():
    """Criterion 2: total_requests equals the number of non-empty lines in access.log."""
    expected = _expected_stats()
    data = _load_report()
    assert data.get("total_requests") == expected["total_requests"], (
        f"expected total_requests={expected['total_requests']}, "
        f"got {data.get('total_requests')!r}"
    )


def test_unique_ips_matches_log():
    """Criterion 3: unique_ips equals the number of distinct client IPs in access.log."""
    expected = _expected_stats()
    data = _load_report()
    assert data.get("unique_ips") == expected["unique_ips"], (
        f"expected unique_ips={expected['unique_ips']}, "
        f"got {data.get('unique_ips')!r}"
    )


def test_top_path_matches_log():
    """Criterion 4: top_path equals the most-requested path (first-seen tie-break)."""
    expected = _expected_stats()
    data = _load_report()
    assert data.get("top_path") == expected["top_path"], (
        f"expected top_path={expected['top_path']!r}, "
        f"got {data.get('top_path')!r}"
    )