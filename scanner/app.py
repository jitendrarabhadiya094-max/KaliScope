import csv
import ipaddress
from datetime import datetime
from pathlib import Path

from flask import Flask, render_template_string, request
from port_scanner import check_port

app = Flask(__name__)

PROJECT_DIR = Path(__file__).resolve().parent.parent
LOG_FILE = PROJECT_DIR / "logs" / "scan_results.csv"

PRIVATE_NETWORKS = [
    ipaddress.ip_network("10.0.0.0/8"),
    ipaddress.ip_network("172.16.0.0/12"),
    ipaddress.ip_network("192.168.0.0/16"),
]

PAGE = """
<!doctype html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>KaliScope</title>
    <style>
        body { font-family: Arial, sans-serif; max-width: 700px; margin: 40px auto; padding: 0 16px; }
        label { display: inline-block; min-width: 150px; margin: 8px 0; }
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
    <h1>KaliScope</h1>
    <p>Scan one authorized host and selected TCP ports.</p>
    <p>Only scan devices you own or have explicit permission to test.</p>

    <form action="/scan" method="post">
        <div>
            <label for="target">Private IPv4 target:</label>
            <input id="target" name="target" value="{{ target_input }}">
        </div>
        <div>
            <label for="ports">Ports (space-separated):</label>
            <input id="ports" name="ports" value="{{ ports_input }}">
        </div>
        <button type="submit">Run scan</button>
    </form>
    <p>Example target: 127.0.0.1. Example ports: 22 80 443 5000. Maximum 20 ports.</p>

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
        target_input="127.0.0.1",
        ports_input="22 80 443 5000",
        error=None,
    )


@app.route("/scan", methods=["POST"])
def run_scan():
    target_input = request.form.get("target", "").strip()
    ports_input = request.form.get("ports", "").strip()

    try:
        target_ip = ipaddress.ip_address(target_input)
    except ValueError:
        target_ip = None

    if target_ip is None or target_ip.version != 4:
        error = "Enter a valid IPv4 address."
    elif not (
        target_ip.is_loopback
        or any(target_ip in network for network in PRIVATE_NETWORKS)
    ):
        error = "Target must be localhost or a private IPv4 address."
    else:
        error = None

    if not error:
        try:
            ports = [int(value) for value in ports_input.split()]
        except ValueError:
            ports = []
            error = "Enter port numbers separated by spaces."

        if not error:
            ports = list(dict.fromkeys(ports))
            if not ports:
                error = "Enter at least one port."
            elif len(ports) > 20:
                error = "Enter no more than 20 ports per scan."
            elif any(port < 1 or port > 65535 for port in ports):
                error = "Ports must be between 1 and 65535."

    if error:
        return render_template_string(
            PAGE,
            results=None,
            scan_time=None,
            target_input=target_input,
            ports_input=ports_input,
            error=error,
        )

    host = str(target_ip)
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
        target_input=target_input,
        ports_input=ports_input,
        error=None,
    )


if __name__ == "__main__":
    app.run(host="127.0.0.1", debug=False)
