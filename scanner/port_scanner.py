import argparse
import socket


def check_port(host, port):
    """Check whether a TCP port is open on the given host."""
    try:
        with socket.create_connection((host, port), timeout=1):
            return True
    except (ConnectionRefusedError, TimeoutError, OSError):
        return False


def main():
    parser = argparse.ArgumentParser(
        description="Check selected TCP ports on localhost."
    )
    parser.add_argument(
        "--ports",
        nargs="+",
        type=int,
        default=[22, 80, 443, 5000],
        help="Ports to check, for example: --ports 22 80 5000",
    )
    args = parser.parse_args()

    host = "127.0.0.1"
    print(f"Checking selected ports on {host}:")

    for port in args.ports:
        if not 1 <= port <= 65535:
            print(f"Invalid port: {port} (use 1-65535)")
            continue

        status = "OPEN" if check_port(host, port) else "CLOSED"
        print(f"Port {port}: {status}")


if __name__ == "__main__":
    main()
