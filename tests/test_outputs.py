import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")

def load_report():
    """Helper function to load the parsed JSON report."""
    assert REPORT_PATH.exists(), "report.json was not created at /app/report.json"
    with open(REPORT_PATH, "r") as f:
        return json.load(f)

def test_instruction_1_total_requests():
    """1. The report must contain a 'total_requests' key with the exact integer count."""
    data = load_report()
    assert data.get("total_requests") == 6, f"Expected 6 requests, got {data.get('total_requests')}"

def test_instruction_2_unique_ips():
    """2. The report must contain a 'unique_ips' key with the exact integer count of unique IPs."""
    data = load_report()
    assert data.get("unique_ips") == 3, f"Expected 3 unique IPs, got {data.get('unique_ips')}"

def test_instruction_3_top_path():
    """3. The report must contain a 'top_path' key with the most frequently requested path string."""
    data = load_report()
    assert data.get("top_path") == "/index.html", f"Expected /index.html, got {data.get('top_path')}"