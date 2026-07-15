import json
from pathlib import Path

def test_criterion_1():
    """Verifies Success Criterion 1: The output report is a valid JSON file saved at /app/report.json."""
    path = Path("/app/report.json")
    assert path.exists(), "report.json does not exist"
    with open(path) as f:
        data = json.load(f)
    assert isinstance(data, dict), "report.json top-level must be a JSON object"

def test_criterion_2():
    """Verifies Success Criterion 2: The JSON contains a key total_requests representing the total number of requests in the log."""
    with open("/app/report.json") as f:
        data = json.load(f)
    assert "total_requests" in data, "missing key 'total_requests'"
    assert data["total_requests"] == 6, f"expected total_requests=6, got {data['total_requests']}"

def test_criterion_3():
    """Verifies Success Criterion 3: The JSON contains a key unique_ips representing the number of unique client IP addresses."""
    with open("/app/report.json") as f:
        data = json.load(f)
    assert "unique_ips" in data, "missing key 'unique_ips'"
    assert data["unique_ips"] == 3, f"expected unique_ips=3, got {data['unique_ips']}"

def test_criterion_4():
    """Verifies Success Criterion 4: The JSON contains a key top_path representing the most frequently requested path."""
    with open("/app/report.json") as f:
        data = json.load(f)
    assert "top_path" in data, "missing key 'top_path'"
    assert data["top_path"] == "/index.html", f"expected top_path='/index.html', got {data['top_path']}"
