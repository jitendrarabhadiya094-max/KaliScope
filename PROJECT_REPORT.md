# NetShield – Network Security Scanner

## Project Summary

NetShield is a beginner-friendly Python project for checking the reachability of one authorized host and scanning selected TCP ports. It provides a local Flask dashboard, records dashboard scan results in a CSV file, and creates a text report from the latest scan.

## Problem Statement

Administrators and learners need a simple way to understand whether a host responds to ping and whether selected TCP ports accept connections. NetShield demonstrates these basic checks in a controlled, authorized setting.

## Objectives

- Check whether one localhost or private IPv4 host responds to ping.
- Check up to 20 selected TCP ports on one allowed host.
- Display port scan results in a local web dashboard.
- Save dashboard scan results to a CSV log.
- Generate a text report from the latest logged scan.

## Scope and Safety

The tools accept localhost or one private IPv4 address at a time. They do not scan address ranges. Only test devices you own or have explicit permission to assess.

## Tools and Technologies

- Operating system: Kali Linux
- Language: Python 3
- Web framework: Flask
- Data format: CSV
- Network methods: ICMP ping and TCP connection attempts

## Main Components

- scanner/app.py — Flask dashboard, input validation, TCP port scans, and CSV logging.
- scanner/port_scanner.py — command-line checker for selected TCP ports on localhost.
- scanner/host_discovery.py — ping-based reachability check for one localhost or private IPv4 address.
- scanner/create_report.py — creates a timestamped text report from the latest CSV scan.
- logs/scan_results.csv — dashboard scan history.
- reports/ — generated text reports.

## How It Works

1. The user enters one IPv4 target and a space-separated list of ports in the dashboard.
2. NetShield accepts only localhost or a private IPv4 address.
3. It validates that each port is between 1 and 65535 and limits each scan to 20 ports.
4. The scanner attempts a TCP connection to each selected port.
5. The dashboard displays each result and appends it to the CSV log.
6. The report script reads the latest scan from the CSV file and writes a timestamped text report.

## Verification Performed

- Confirmed the dashboard runs locally at 127.0.0.1:5000.
- Confirmed port 5000 reports OPEN while the Flask server is running and CLOSED after it is stopped.
- Confirmed a selected-port scan of a private IPv4 address completes.
- Confirmed an out-of-range port such as 70000 is rejected.
- Confirmed the ping tool received a reply from the Kali machine's own private IPv4 address.
- Confirmed dashboard scan results are written to CSV and can be included in a generated report.

## Limitations

- The scanner checks one host at a time; it does not perform subnet discovery or range scanning.
- The ping check may receive no reply if a host blocks ICMP, even when the host is online.
- A port shown as CLOSED may have refused the connection or timed out; the current version does not distinguish those cases.
- The Flask development server is intended for local learning and is not a production deployment.

## Conclusion

NetShield demonstrates basic host reachability checks and TCP port scanning using Python. It includes input validation, local logging, a dashboard, and a simple report generator. It is intended for learning and authorized testing only.
