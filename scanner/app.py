
import csv
import ipaddress
from datetime import datetime
from pathlib import Path
from flask import Flask, render_template_string, request
from port_scanner import check_port
from nmap_scanner import scan_host

app = Flask(__name__)

PROJECT_DIR = Path(__file__).resolve().parent.parent
LOG_FILE = PROJECT_DIR / "logs" / "scan_results_detailed.csv"
DETAILED_LOG_FILE = PROJECT_DIR / "logs" / "scan_results_detailed.csv"
PRIVATE_NETWORKS = [
    ipaddress.ip_network("10.0.0.0/8"),
    ipaddress.ip_network("172.16.0.0/12"),
    ipaddress.ip_network("192.168.0.0/16"),
]

IPV6_PRIVATE_NETWORK = ipaddress.ip_network("fc00::/7")

PAGE = """
<!doctype html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>KaliScope</title>
    <style>
    #matrix-rain {
        position: fixed;
        inset: 0;
        width: 100%;
        height: 100%;
        z-index: -1;
        pointer-events: none;
        opacity: 0.22;
    }

    * {
        box-sizing: border-box;
    }

    body {
        font-family: "Courier New", monospace;
        background: #020804;
        color: #00ff41;
        max-width: 1000px;
        margin: 40px auto;
        padding: 25px;
        border: 1px solid #00ff41;
        box-shadow: 0 0 20px #00ff4133;
    }

    h1, h2 {
        color: #00ff41;
        text-shadow: 0 0 12px #00ff41;
        text-align: center;
        letter-spacing: 3px;
    }

    label {
        display: inline-block;
        min-width: 180px;
        margin: 12px 0;
        color: #00ff41;
    }

    input, select {
        background: #06140a;
        color: #00ff41;
        border: 1px solid #00ff41;
        padding: 10px;
        width: 260px;
        font-family: inherit;
        outline: none;
    }

    input:focus, select:focus {
        box-shadow: 0 0 12px #00ff41;
    }

    button {
        background: #00ff41;
        color: #001b08;
        border: 1px solid #00ff41;
        padding: 12px 25px;
        margin-top: 15px;
        font-family: inherit;
        font-weight: bold;
        cursor: pointer;
        text-transform: uppercase;
        letter-spacing: 2px;
    }

    button:hover {
        background: #001b08;
        color: #00ff41;
        box-shadow: 0 0 18px #00ff41;
    }

    table {
        border-collapse: collapse;
        width: 100%;
        margin-top: 25px;
        background: #041008;
    }

    th, td {
        border: 1px solid #008f2b;
        padding: 12px;
        text-align: left;
    }

    th {
        background: #063313;
        color: #00ff41;
        text-shadow: 0 0 8px #00ff41;
    }

    td {
        color: #b6ffca;
    }

    tr:hover {
        background: #0b2813;
    }

    .open {
        color: #00ff41;
        font-weight: bold;
        text-shadow: 0 0 8px #00ff41;
    }

    .closed {
        color: #888;
    }

    .error {
        color: #ff3333;
        font-weight: bold;
    }

    @media (max-width: 700px) {
        body {
            margin: 10px;
            padding: 15px;
        }

        input, select {
            width: 100%;
        }

        table {
            font-size: 12px;
        }
    }
</style>
</head>
<body>
    <canvas id="matrix-rain"></canvas>
    <h1>⚡ KALISCOPE ⚡</h1>
    <h2>NETWORK SECURITY SCANNER</h2>
    <form action="/scan" method="post">
        <div>
            <label for="target">Private IPv4 / IPv6 target:</label>
            <input id="target" name="target" value="{{ target_input }}">
        </div>
        <div>
            <label for="ports">Ports (space-separated):</label>
            <input id="ports" name="ports" value="{{ ports_input }}">
        </div>
        <div>
    <label for="scan_mode">Scan Mode:</label>
    <select id="scan_mode" name="scan_mode">
        <option value="basic">Basic Scan</option>
        <option value="nmap">Nmap Scan</option>
    </select>
</div>
        <button type="submit">Run scan</button>
    </form>

    <p>Example IPv4: 127.0.0.1</p>
    <p>Example IPv6: ::1</p>
    <p>Example ports: 22 80 443 5000. Maximum 20 ports.</p>

    {% if error %}
    <p class="error">{{ error }}</p>
    {% endif %}

    {% if results %}
    <p>Scan time: {{ scan_time }}</p>
    <table>
                <tr>
            <th>Host</th>
            <th>Protocol</th>
            <th>Port</th>
            <th>Status</th>
            <th>Service</th>
            <th>Product</th>
            <th>Version</th>
        </tr>

        {% for result in results %}
        <tr>
            <td>{{ result.host }}</td>
            <td>{{ result.protocol }}</td>
            <td>{{ result.port }}</td>
            <td class="{{ result.status|lower }}">{{ result.status }}</td>
            <td>{{ result.service }}</td>
            <td>{{ result.product }}</td>
            <td>{{ result.version }}</td>
        </tr>
        {% endfor %}
    </table>
    {% endif %}

<script>
const canvas = document.getElementById("matrix-rain");
const ctx = canvas.getContext("2d");

const characters = "01アイウエオカキクケコサシスセソタチツテト";
const fontSize = 16;
let columns = 0;
let drops = [];

function resizeCanvas() {
    canvas.width = window.innerWidth;
    canvas.height = window.innerHeight;
    columns = Math.floor(canvas.width / fontSize);
    drops = Array(columns).fill(1);
}

function drawMatrix() {
    ctx.fillStyle = "rgba(0, 0, 0, 0.08)";
    ctx.fillRect(0, 0, canvas.width, canvas.height);

    ctx.fillStyle = "#00ff41";
    ctx.font = fontSize + "px monospace";

    for (let i = 0; i < drops.length; i++) {
        const character = characters[
            Math.floor(Math.random() * characters.length)
        ];

        ctx.fillText(character, i * fontSize, drops[i] * fontSize);

        if (drops[i] * fontSize > canvas.height && Math.random() > 0.975) {
            drops[i] = 0;
        }

        drops[i]++;
    }
}

resizeCanvas();
window.addEventListener("resize", resizeCanvas);
setInterval(drawMatrix, 50);
</script>
</body>

</html>
"""


def is_allowed_target(target):
    if target.is_loopback:
        return True

    if isinstance(target, ipaddress.IPv4Address):
        return any(target in network for network in PRIVATE_NETWORKS)

    if isinstance(target, ipaddress.IPv6Address):
        return target in IPV6_PRIVATE_NETWORK

    return False


def save_results(results, scan_time):
    DETAILED_LOG_FILE.parent.mkdir(parents=True, exist_ok=True)
    file_exists = DETAILED_LOG_FILE.exists()

    fieldnames = [
        "scan_time",
        "host",
        "protocol",
        "port",
        "status",
        "service",
        "product",
        "version"
    ]

    with DETAILED_LOG_FILE.open("a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        if not file_exists:
            writer.writeheader()

        for result in results:
            writer.writerow({
                "scan_time": scan_time,
                **result
            })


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
    scan_mode = request.form.get("scan_mode", "basic")
    try:
        target_ip = ipaddress.ip_address(target_input)
    except ValueError:
        target_ip = None

    if target_ip is None:
        error = "Enter a valid IPv4 or IPv6 address."
    elif not is_allowed_target(target_ip):
        error = "Target must be localhost or a private IPv4/IPv6 address."
    else:
        error = None
    if scan_mode not in ("basic", "nmap"):
        error = "Invalid scan mode selected."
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

    if scan_mode == "basic":
        for port in ports:
            status = "OPEN" if check_port(host, port) else "CLOSED"
            results.append({
                "host": host,
                "port": port,
                "status": status,
                "protocol": "tcp",
                "service": "",
                "product": "",
                "version": ""
            })

    elif scan_mode == "nmap":
        try:
            nmap_results = scan_host(host, ports)

            for item in nmap_results:
                results.append({
                    "host": item["host"],
                    "port": item["port"],
                    "status": item["state"].upper(),
                    "protocol": item["protocol"],
                    "service": item["service"],
                    "product": item["product"],
                    "version": item["version"]
                })

        except (ValueError, RuntimeError) as scan_error:
            return render_template_string(
                PAGE,
                results=None,
                scan_time=None,
                target_input=target_input,
                ports_input=ports_input,
                error=str(scan_error),
            )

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
