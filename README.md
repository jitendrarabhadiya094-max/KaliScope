# 🔐 KaliScope – Network Security Scanner

KaliScope is a Python-based Network Security Scanner developed under GUJJU CYBERX. It features IPv4/IPv6 scanning, Nmap integration, and a Matrix-style dashboard.

## 🚀 Features

- Matrix-style hacker dashboard
- Animated Matrix Digital Rain background
- Neon green terminal interface
- IPv4 and IPv6 support
- Basic TCP Port Scanner
- Nmap Scan with service and version detection
- Host Discovery using ping
- Detailed CSV scan logs
- Automatic text report generation
- One-touch Desktop Launcher
- Maximum 20 selected TCP ports per scan

## 🛠 Technologies

- Python
- Flask
- Nmap
- python-nmap
- HTML, CSS and JavaScript
- CSV

## 💻 Requirements

- Kali Linux
- Python 3
- Nmap
- Python virtual environment

## 📦 Installation

Clone the repository:

    git clone YOUR_GITHUB_REPOSITORY_URL
    cd NetShield

Create and activate virtual environment:

    python3 -m venv venv
    source venv/bin/activate

Install dependencies:

    pip install -r requirements.txt

Install Nmap:

    sudo apt install nmap

## ▶️ Run Dashboard

    python scanner/app.py

Open in browser:

    http://127.0.0.1:5000

## 🔍 Basic Port Scanner

IPv4:

    python scanner/port_scanner.py --host 127.0.0.1 --ports 22 80 443 5000

IPv6:

    python scanner/port_scanner.py --host ::1 --ports 22 80 443 5000

## 🌐 Host Discovery

IPv4:

    python scanner/host_discovery.py 127.0.0.1

IPv6:

    python scanner/host_discovery.py ::1

## 📊 Scan Reports

Detailed scan results:

    logs/scan_results_detailed.csv

Generate text report:

    python scanner/create_report.py

Reports are saved in:

    reports/

## 🖥 Desktop Launcher

Double-click the KaliScope desktop icon to start the dashboard and open it in your browser.

## 📁 Project Structure

    NetShield/
    ├── logs/
    ├── reports/
    ├── scanner/
    │   ├── app.py
    │   ├── port_scanner.py
    │   ├── host_discovery.py
    │   ├── nmap_scanner.py
    │   └── create_report.py
    ├── run.sh
    ├── requirements.txt
    ├── README.md
    └── PROJECT_REPORT.md

## 🔒 Safety and Limitations

- Scan localhost or authorized private IP addresses only.
- One target host per scan.
- Maximum 20 selected TCP ports per scan.
- No subnet-wide scanning.
- No vulnerability exploitation.
- Only scan systems you own or have explicit permission to test.

## 📄 Project Report

See `PROJECT_REPORT.md` for project scope, design, verification and limitations.

---

**Project:** KaliScope
**Brand:** GUJJU CYBERX
**Purpose:** Educational Network Security Project