import json
from pathlib import Path


REPORT_PATH = Path("/app/report.json")


def load_report():
    with REPORT_PATH.open(encoding="utf-8") as report_file:
        return json.load(report_file)


def test_report_schema():
    """Success criterion 1: the report is one JSON object with exactly the required keys."""
    report = load_report()
    assert isinstance(report, dict)
    assert set(report) == {"total_requests", "unique_ips", "top_path"}


def test_total_requests():
    """Success criterion 2: total_requests counts every non-empty request record."""
    report = load_report()
    assert type(report["total_requests"]) is int
    assert report["total_requests"] == 6


def test_unique_ips():
    """Success criterion 3: unique_ips counts the distinct client IP addresses."""
    report = load_report()
    assert type(report["unique_ips"]) is int
    assert report["unique_ips"] == 3


def test_top_path():
    """Success criterion 4: top_path is the most frequently requested path."""
    report = load_report()
    assert isinstance(report["top_path"], str)
    assert report["top_path"] == "/index.html"
