
#!/usr/bin/env python3

"""
Disk Usage Monitor

Description:
    Identifies mounted disk partitions and reports
    their storage utilization.

Purpose:
    Helps IT support technicians and system
    administrators identify storage constraints
    and partitions approaching capacity.
"""

import argparse
import psutil


def format_bytes(size):
    """Convert bytes into a human-readable format."""

    for unit in ["B", "KB", "MB", "GB", "TB"]:
        if size < 1024:
            return f"{size:.2f} {unit}"
        size /= 1024

    return f"{size:.2f} PB"


def monitor_disks(threshold=80):
    """Check disk partitions and report storage utilization."""

    partitions = psutil.disk_partitions(all=False)

    if not partitions:
        print("[WARNING] No disk partitions detected.")
        return

    print("\n" + "=" * 65)
    print("                    DISK USAGE REPORT")
    print("=" * 65)

    warnings = 0

    for partition in partitions:

        try:
            usage = psutil.disk_usage(partition.mountpoint)

            utilization = usage.percent

            print(f"\nDevice: {partition.device}")
            print(f"Mount Point: {partition.mountpoint}")
            print(f"Filesystem: {partition.fstype}")
            print("-" * 45)

            print(f"Total Capacity: {format_bytes(usage.total)}")
            print(f"Used Space: {format_bytes(usage.used)}")
            print(f"Available Space: {format_bytes(usage.free)}")
            print(f"Utilization: {utilization}%")

            if utilization >= threshold:
                print("[WARNING] Disk usage exceeds threshold!")
                warnings += 1
            else:
                print("[OK] Disk utilization is within limits.")

        except PermissionError:
            print(f"\n[ERROR] Permission denied: {partition.mountpoint}")

        except OSError as error:
            print(f"\n[ERROR] Unable to inspect {partition.mountpoint}: {error}")

    print("\n" + "=" * 65)
    print("                    MONITORING SUMMARY")
    print("=" * 65)

    print(f"Partitions Checked: {len(partitions)}")
    print(f"Partitions Exceeding Threshold: {warnings}")
    print(f"Warning Threshold: {threshold}%")

    if warnings:
        print("\n[ALERT] One or more partitions require attention.")
    else:
        print("\n[OK] All accessible partitions are within limits.")

    print("=" * 65 + "\n")


if __name__ == "__main__":

    parser = argparse.ArgumentParser(
        description="Monitor disk utilization and storage capacity."
    )

    parser.add_argument(
        "-t", "--threshold",
        type=float,
        default=80,
        help="Disk utilization warning threshold (default: 80%%)"
    )

    args = parser.parse_args()

    if not 0 < args.threshold <= 100:
        parser.error("Threshold must be greater than 0 and at most 100.")

    monitor_disks(args.threshold)
