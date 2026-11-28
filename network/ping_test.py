
#!/usr/bin/env python3

"""
Network Ping Tester

Description:
    Tests network connectivity to a specified hostname
    or IP address using the system ping utility.

Purpose:
    Provides a simple way to diagnose network
    connectivity issues from the command line.
"""

import argparse
import platform
import subprocess


def ping_host(hostname, count=4, timeout=2):
    """Ping a host and report connectivity status."""

    operating_system = platform.system()

    if operating_system == "Windows":
        command = ["ping", "-n", str(count),
                   "-w", str(timeout * 1000), hostname]

    elif operating_system == "Darwin":
        command = ["ping", "-c", str(count),
                   "-W", str(timeout * 1000), hostname]

    else:
        command = ["ping", "-c", str(count),
                   "-W", str(timeout), hostname]

    print(f"\nTesting connectivity to: {hostname}")
    print("-" * 45)

    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=(count * timeout) + 5
        )

        print(result.stdout)

        if result.returncode == 0:
            print(f"[SUCCESS] {hostname} is reachable.")
        else:
            print(f"[FAILED] No successful ping response from {hostname}.")

        return result.returncode == 0

    except subprocess.TimeoutExpired:
        print("[ERROR] Ping operation timed out.")
        return False

    except FileNotFoundError:
        print("[ERROR] Ping utility was not found on this system.")
        return False

    except OSError as error:
        print(f"[ERROR] System error: {error}")
        return False


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Network connectivity testing utility"
    )

    parser.add_argument(
        "hostname",
        help="Hostname or IP address to test"
    )

    parser.add_argument(
        "-c", "--count",
        type=int,
        default=4,
        help="Number of ping requests (default: 4)"
    )

    parser.add_argument(
        "-t", "--timeout",
        type=int,
        default=2,
        help="Timeout per request in seconds (default: 2)"
    )

    args = parser.parse_args()

    if args.count < 1 or args.timeout < 1:
        parser.error("Count and timeout must be positive integers.")

    ping_host(args.hostname, args.count, args.timeout)
