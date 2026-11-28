
#!/usr/bin/env python3

"""
TCP Port Scanner - Network Diagnostics Utility

Scans a target IP address or hostname for open TCP ports.
Supports individual ports and port ranges, configurable connection
timeouts, service identification, and scan result summaries.
"""

import argparse
import socket
from datetime import datetime


def scan_port(target, port, timeout):
    """Attempt a TCP connection to a target port."""
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.settimeout(timeout)
            result = sock.connect_ex((target, port))

            if result == 0:
                try:
                    service = socket.getservbyport(port, "tcp")
                except OSError:
                    service = "Unknown"

                return "OPEN", service

            return "CLOSED", "Unknown"

    except socket.timeout:
        return "TIMEOUT", "Unknown"
    except OSError:
        return "ERROR", "Unknown"


def main():
    parser = argparse.ArgumentParser(
        description="TCP Port Scanner - Network Diagnostics Tool"
    )

    parser.add_argument("target", help="Target IP address or hostname")
    parser.add_argument(
        "-p", "--ports",
        default="1-1024",
        help="Port or port range (default: 1-1024)"
    )
    parser.add_argument(
        "-t", "--timeout",
        type=float,
        default=0.5,
        help="Connection timeout in seconds (default: 0.5)"
    )

    args = parser.parse_args()

    if args.timeout <= 0:
        parser.error("Timeout must be greater than zero.")

    try:
        target_ip = socket.gethostbyname(args.target)
    except socket.gaierror:
        parser.error("Unable to resolve target hostname.")

    try:
        if "-" in args.ports:
            start, end = map(int, args.ports.split("-"))
        else:
            start = end = int(args.ports)

        if not (1 <= start <= end <= 65535):
            raise ValueError

    except ValueError:
        parser.error("Invalid port specification. Use 80 or 1-1024.")

    print("\nTCP PORT SCANNER")
    print("=" * 55)
    print(f"Target: {args.target} ({target_ip})")
    print(f"Port range: {start}-{end}")
    print(f"Timeout: {args.timeout} seconds")
    print(f"Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 55)

    results = {
        "OPEN": 0,
        "CLOSED": 0,
        "TIMEOUT": 0,
        "ERROR": 0
    }

    for port in range(start, end + 1):
        status, service = scan_port(target_ip, port, args.timeout)
        results[status] += 1

        if status == "OPEN":
            print(f"[OPEN]    Port {port:<6} Service: {service}")
        elif status == "TIMEOUT":
            print(f"[TIMEOUT] Port {port}")
        elif status == "ERROR":
            print(f"[ERROR]   Port {port}")

    print("\nSCAN SUMMARY")
    print("-" * 55)
    print(f"Open ports:    {results['OPEN']}")
    print(f"Closed ports:  {results['CLOSED']}")
    print(f"Timed out:     {results['TIMEOUT']}")
    print(f"Errors:        {results['ERROR']}")
    print("-" * 55)
    print("Scan complete.")


if __name__ == "__main__":
    main()
