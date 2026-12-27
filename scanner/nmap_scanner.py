
import ipaddress
from python_nmap import PortScanner, PortScannerError


PRIVATE_NETWORKS = [
    ipaddress.ip_network("10.0.0.0/8"),
    ipaddress.ip_network("172.16.0.0/12"),
    ipaddress.ip_network("192.168.0.0/16"),
]

IPV6_PRIVATE_NETWORK = ipaddress.ip_network("fc00::/7")


def is_allowed_target(target):
    try:
        ip = ipaddress.ip_address(target)
    except ValueError:
        return False

    if ip.is_loopback:
        return True

    if isinstance(ip, ipaddress.IPv4Address):
        return any(ip in network for network in PRIVATE_NETWORKS)

    if isinstance(ip, ipaddress.IPv6Address):
        return ip in IPV6_PRIVATE_NETWORK

    return False


def scan_host(target, ports):
    if not is_allowed_target(target):
        raise ValueError("Use localhost or an authorized private IP.")

    if not ports or len(ports) > 20:
        raise ValueError("Select between 1 and 20 ports.")

    if any(not isinstance(port, int) or port < 1 or port > 65535 for port in ports):
        raise ValueError("Ports must be between 1 and 65535.")

    scanner = PortScanner()

    arguments = "-6 -sT -sV --version-light --host-timeout 30s" if ipaddress.ip_address(target).version == 6 else "-sT -sV --version-light --host-timeout 30s"

    try:
        scanner.scan(
            hosts=target,
            ports=",".join(str(port) for port in ports),
            arguments=arguments,
            sudo=False,
        )
    except PortScannerError as error:
        raise RuntimeError(f"Nmap scan failed: {error}") from error

    results = []

    if target not in scanner.all_hosts():
        return results

    host_data = scanner[target]

    for protocol in host_data.all_protocols():
        for port in host_data[protocol].keys():
            service = host_data[protocol][port]

            results.append({
                "host": target,
                "protocol": protocol,
                "port": port,
                "state": service.get("state", "unknown"),
                "service": service.get("name", "unknown"),
                "product": service.get("product", ""),
                "version": service.get("version", ""),
            })

    return results
