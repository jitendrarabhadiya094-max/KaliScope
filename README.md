# NetShield

A beginner-friendly Python project for checking selected TCP ports on localhost or one authorized private IPv4 host.

## Features

- Scans localhost or one private IPv4 address only
- Shows results in a Flask dashboard
- Saves dashboard scans in logs/scan_results.csv
- Includes a command-line port checker

## Requirements

- Kali Linux
- Python 3
- Flask

## Setup

From the project folder, activate the virtual environment:

    source venv/bin/activate

Install the required packages:

    pip install -r requirements.txt

## Run the dashboard

Start the dashboard:

    python scanner/app.py

Open http://127.0.0.1:5000 in Firefox and click Run scan. Stop the server by pressing Ctrl+C in its terminal.

## Run the command-line checker

    python scanner/port_scanner.py --ports 22 5000 8080

## Scan results

Dashboard scans are appended to logs/scan_results.csv.

## Safety

This project accepts localhost or one private IPv4 address. Only scan devices you own or have explicit permission to test; it does not scan address ranges.

## Generate a text report

After a dashboard scan, run:

    python scanner/create_report.py

The timestamped report is saved in the reports folder.

## Check one authorized host

Run the ping-based reachability check for one localhost or private IPv4 address:

    python scanner/host_discovery.py 10.0.2.15

A missing ping reply does not prove that a host is offline; it may block ping.
Only check devices you own or have explicit permission to test.

## Project report

See PROJECT_REPORT.md for the project scope, design, verification, and limitations.
