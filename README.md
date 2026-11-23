# NetShield

A beginner-friendly Python project for checking selected TCP ports on this Kali Linux machine.

## Features

- Scans localhost only: 127.0.0.1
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

This project checks only 127.0.0.1, which is this machine. Scan other systems only with their owner's permission.

## Generate a text report

After a dashboard scan, run:

    python scanner/create_report.py

The timestamped report is saved in the reports folder.
