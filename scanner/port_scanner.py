
import argparse
import ipaddress
import socket


def check_port(host, port):
    """Check whether a TCP port is open on the given host."""
    try:
        with socket.create_connection((host, port), timeout=1):
            return True
    except (ConnectionRefusedError, TimeoutError, OSError):
        return False


def is_allowed_target(target):
    """Allow localhost and private IPv4/IPv6 addresses."""
    try:
        ip = ipaddress.ip_address(target)
    except ValueError:
        return False

    if ip.is_loopback:
        return True

    if isinstance(ip, ipaddress.IPv4Address):
        return ip.is_private

    if isinstance(ip, ipaddress.IPv6Address):
        return ip.is_private

    return False


def main():
    parser = argparse.ArgumentParser(
        description="Scan selected TCP ports on one authorized private host."
    )

    parser.add_argument(
        "--host",
        default="127.0.0.1",
        help="Target IPv4 or IPv6 address."
    )

    parser.add_argument(
        "--ports",
        nargs="+",
        type=int,
        default=[22, 80, 443, 5000],
        help="Ports to check."
    )

    args = parser.parse_args()

    if not is_allowed_target(args.host):
        parser.error("Use localhost or an authorized private IP address.")

    ports = list(dict.fromkeys(args.ports))

    if len(ports) > 20:
        parser.error("Maximum 20 ports allowed per scan.")

    if any(port < 1 or port > 65535 for port in ports):
        parser.error("Ports must be between 1 and 65535.")

    print(f"Scanning target: {args.host}")

    for port in ports:
        status = "OPEN" if check_port(args.host, port) else "CLOSED"
        print(f"Port {port}: {status}")


if __name__ == "__main__":
    main()
