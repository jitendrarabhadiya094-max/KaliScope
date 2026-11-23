import argparse
import ipaddress
import subprocess

PRIVATE_NETWORKS = [
    ipaddress.ip_network("10.0.0.0/8"),
    ipaddress.ip_network("172.16.0.0/12"),
    ipaddress.ip_network("192.168.0.0/16"),
]


def main():
    parser = argparse.ArgumentParser(
        description="Check whether one authorized private IPv4 host responds to ping."
    )
    parser.add_argument(
        "target",
        help="One IPv4 address, such as 127.0.0.1 or 10.0.2.15",
    )
    args = parser.parse_args()

    try:
        target = ipaddress.ip_address(args.target)
    except ValueError:
        parser.error("Enter a valid IPv4 address.")

    if target.version != 4:
        parser.error("Only IPv4 addresses are supported.")

    allowed = target.is_loopback or any(
        target in network for network in PRIVATE_NETWORKS
    )
    if not allowed:
        parser.error("Use localhost or one private IPv4 address.")

    print(f"Pinging one host: {target}")

    try:
        result = subprocess.run(
            ["ping", "-c", "1", "-W", "1", str(target)],
            capture_output=True,
            text=True,
            timeout=3,
            check=False,
        )
    except FileNotFoundError:
        print("The ping command was not found on this system.")
        return
    except subprocess.TimeoutExpired:
        print("No ping reply in time. The host may be offline or block ping.")
        return

    if result.returncode == 0:
        print("Ping reply received: the host appears reachable.")
    else:
        print("No ping reply. The host may be offline or block ping.")


if __name__ == "__main__":
    main()
