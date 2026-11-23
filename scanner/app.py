import csv
from datetime import datetime
from pathlib import Path

from flask import Flask, render_template_string, request
from port_scanner import check_port

app = Flask(__name__)

PROJECT_DIR = Path(__file__).resolve().parent.parent
LOG_FILE = PROJECT_DIR / "logs" / "scan_results.csv"

PAGE = """
<!doctype html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>NetShield</title>
    <style>
        body { font-family: Arial, sans-serif; max-width: 700px; margin: 40px auto; padding: 0 16px; }
        input { padding: 8px; width: 240px; }
        button { padding: 9px 14px; cursor: pointer; }
        table { border-collapse: collapse; width: 100%; margin-top: 20px; }
        th, td { border: 1px solid #ccc; padding: 10px; text-align: left; }
        th { background: #eee; }
        .open { color: green; font-weight: bold; }
        .closed { color: #666; }
        .error { color: #b00020; }
    </style>
</head>
<body>
    <h1>NetShield</h1>
    <p>Localhost TCP port scan results (127.0.0.1)</p>

    <form action="/scan" method="post">
        <label for="ports">Ports (space-separated):</label>
        <input id="ports" name="ports" value="{{ ports_input }}">
        <button type="submit">Run scan</button>
    </form>
    <p>Example: 22 80 443 5000. Maximum 20 ports per scan.</p>

    {% if error %}
    <p class="error">{{ error }}</p>
    {% endif %}

    {% if results %}
    <p>Scan time: {{ scan_time }}</p>
    <table>
        <tr><th>Host</th><th>Port</th><th>Status</th></tr>
        {% for result in results %}
        <tr>
            <td>{{ result.host }}</td>
            <td>{{ result.port }}</td>
            <td class="{{ result.status|lower }}">{{ result.status }}</td>
        </tr>
        {% endfor %}
    </table>
    {% endif %}
</body>
</html>
"""


def save_results(results, scan_time):
    LOG_FILE.parent.mkdir(parents=True, exist_ok=True)
    file_exists = LOG_FILE.exists()

    with LOG_FILE.open("a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["scan_time", "host", "port", "status"],
        )
        if not file_exists:
            writer.writeheader()

        for result in results:
            writer.writerow({"scan_time": scan_time, **result})


@app.route("/")
def home():
    return render_template_string(
        PAGE,
        results=None,
        scan_time=None,
        ports_input="22 80 443 5000",
        error=None,
    )


@app.route("/scan", methods=["POST"])
def run_scan():
    ports_input = request.form.get("ports", "").strip()

    try:
        ports = [int(value) for value in ports_input.split()]
    except ValueError:
        return render_template_string(
            PAGE,
            results=None,
            scan_time=None,
            ports_input=ports_input,
            error="Enter port numbers separated by spaces.",
        )

    if not ports:
        error = "Enter at least one port."
    elif len(ports) > 20:
        error = "Enter no more than 20 ports per scan."
    elif any(port < 1 or port > 65535 for port in ports):
        error = "Ports must be between 1 and 65535."
    else:
        error = None

    if error:
        return render_template_string(
            PAGE,
            results=None,
            scan_time=None,
            ports_input=ports_input,
            error=error,
        )

    host = "127.0.0.1"
    results = []

    for port in ports:
        status = "OPEN" if check_port(host, port) else "CLOSED"
        results.append({"host": host, "port": port, "status": status})

    scan_time = datetime.now().astimezone().isoformat(timespec="seconds")
    save_results(results, scan_time)

    return render_template_string(
        PAGE,
        results=results,
        scan_time=scan_time,
        ports_input=ports_input,
        error=None,
    )


if __name__ == "__main__":
    app.run(debug=False)
