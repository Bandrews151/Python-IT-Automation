
#!/usr/bin/env python3

"""
DNS Lookup Utility

Description:
    Resolves a hostname into its associated IP addresses.

Purpose:
    Demonstrates basic network troubleshooting
    and DNS resolution using Python.
"""

import socket


def dns_lookup(hostname):
    """Resolve a hostname and return its IP addresses."""

    try:
        results = socket.getaddrinfo(hostname, None)

        addresses = sorted({
            result[4][0] for result in results
        })

        print(f"\nDNS Lookup Results: {hostname}")
        print("-" * 40)

        for address in addresses:
            print(f"IP Address: {address}")

    except socket.gaierror:
        print(f"Unable to resolve hostname: {hostname}")


if __name__ == "__main__":
    target = input("Enter hostname: ").strip()

    if target:
        dns_lookup(target)
    else:
        print("Please enter a valid hostname.")
