import csv
from datetime import datetime
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent
LOG_FILE = PROJECT_DIR / "logs" / "scan_results_detailed.csv"
REPORT_DIR = PROJECT_DIR / "reports"


def main():
    if not LOG_FILE.exists():
        print("No scan log found. Run a dashboard scan first.")
        return

    with LOG_FILE.open("r", newline="", encoding="utf-8") as file:
        rows = list(csv.DictReader(file))

    if not rows:
        print("The scan log is empty.")
        return

    latest_scan_time = rows[-1]["scan_time"]
    latest_results = [
        row for row in rows if row["scan_time"] == latest_scan_time
    ]
    targets = sorted({row["host"] for row in latest_results})

    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    report_name = datetime.now().strftime("scan_report_%Y%m%d_%H%M%S_%f.txt")
    report_path = REPORT_DIR / report_name

    open_ports = [
        row for row in latest_results if row["status"] == "OPEN"
    ]

    with report_path.open("w", encoding="utf-8") as file:
        file.write("KaliScope Scan Report\n")
        file.write("=====================\n")
        file.write(f"Scan time: {latest_scan_time}\n")
        file.write(f"Target(s): {', '.join(targets)}\n\n")
        file.write(f"Ports checked: {len(latest_results)}\n")
        file.write(f"Open ports: {len(open_ports)}\n\n")
        file.write("Results:\n")

        for row in latest_results:
            file.write(
                f"- Host: {row['host']} | "
                f"Protocol: {row['protocol']} | "
                f"Port: {row['port']} | "
                f"Status: {row['status']} | "
                f"Service: {row['service'] or 'N/A'} | "
                f"Product: {row['product'] or 'N/A'} | "
                f"Version: {row['version'] or 'N/A'}\n"
            )

    print(f"Report saved to: {report_path}")


if __name__ == "__main__":
    main()
