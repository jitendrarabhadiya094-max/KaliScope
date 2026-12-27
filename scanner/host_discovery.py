
import argparse
import ipaddress
import subprocess

PRIVATE_NETWORKS = [
    ipaddress.ip_network("10.0.0.0/8"),
    ipaddress.ip_network("172.16.0.0/12"),
    ipaddress.ip_network("192.168.0.0/16"),
]

IPV6_PRIVATE_NETWORK = ipaddress.ip_network("fc00::/7")


def is_allowed_target(target):
    if target.is_loopback:
        return True

    if isinstance(target, ipaddress.IPv4Address):
        return any(target in network for network in PRIVATE_NETWORKS)

    if isinstance(target, ipaddress.IPv6Address):
        return target in IPV6_PRIVATE_NETWORK

    return False


def main():
    parser = argparse.ArgumentParser(
        description="Check one authorized private IPv4 or IPv6 host."
    )

    parser.add_argument(
        "target",
        help="One authorized IPv4 or IPv6 address."
    )

    args = parser.parse_args()

    try:
        target = ipaddress.ip_address(args.target)
    except ValueError:
        parser.error("Enter a valid IPv4 or IPv6 address.")

    if not is_allowed_target(target):
        parser.error("Use localhost or one private IP address.")

    command = ["ping"]

    if target.version == 6:
        command.append("-6")

    command.extend(["-c", "1", "-W", "1", str(target)])

    print(f"Pinging one host: {target}")

    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=3,
            check=False,
        )

    except FileNotFoundError:
        print("The ping command was not found on this system.")
        return

    except subprocess.TimeoutExpired:
        print("Ping timed out. Host may be offline or block ping.")
        return

    if result.returncode == 0:
        print("Ping reply received: host appears reachable.")
    else:
        print("No ping reply. Host may be offline or block ping.")


if __name__ == "__main__":
    main()
