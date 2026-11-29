#!/usr/bin/env python3

"""
IP Address Validator - Network Utility

Validates IPv4 and IPv6 addresses and reports address information,
including IP version, private address status, loopback status,
and global address classification.
"""

import argparse
import ipaddress


def validate_ip(address):
    """Validate an IPv4 or IPv6 address."""
    try:
        ip = ipaddress.ip_address(address)
        return ip
    except ValueError:
        return None


def main():
    parser = argparse.ArgumentParser(
        description="Validate IPv4 and IPv6 addresses."
    )

    parser.add_argument(
        "address",
        help="IP address to validate"
    )

    args = parser.parse_args()

    ip = validate_ip(args.address)

    if ip:
        print(f"[+] Valid IP address: {ip}")
        print(f"    Version: IPv{ip.version}")
        print(f"    Private: {ip.is_private}")
        print(f"    Loopback: {ip.is_loopback}")
        print(f"    Global: {ip.is_global}")
    else:
        print(f"[-] Invalid IP address: {args.address}")


if __name__ == "__main__":
    main()
