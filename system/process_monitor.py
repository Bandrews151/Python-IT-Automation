#!/usr/bin/env python3

"""
Process Monitor - System Administration Utility

Monitors running system processes and reports resource utilization,
including CPU and memory usage. Supports sorting processes, filtering
by process name, limiting displayed results, and continuous monitoring
with configurable refresh intervals.
"""

import argparse
import os
import time

import psutil


def get_processes():
    """Retrieve information about running processes."""

    processes = []

    for process in psutil.process_iter(
        ["pid", "name", "username", "memory_percent"]
    ):
        try:
            process.cpu_percent()

        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue

        processes.append(process)

    # Allow time for CPU usage measurements.
    psutil.cpu_percent(interval=1)

    process_data = []

    for process in processes:
        try:
            process_data.append({
                "pid": process.pid,
                "name": process.name() or "Unknown",
                "username": process.username() or "Unknown",
                "cpu": process.cpu_percent(),
                "memory": process.memory_percent()
            })

        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue

    return process_data


def filter_processes(processes, keyword=None):
    """Filter processes by name."""

    if not keyword:
        return processes

    return [
        process for process in processes
        if keyword.lower() in process["name"].lower()
    ]


def sort_processes(processes, sort_by):
    """Sort processes by CPU or memory consumption."""

    return sorted(
        processes,
        key=lambda process: process[sort_by],
        reverse=True
    )


def display_processes(processes):
    """Display process information in a formatted table."""

    if not processes:
        print("\nNo matching processes found.")
        return

    print(
        f"\n{'PID':<10}"
        f"{'PROCESS NAME':<30}"
        f"{'USERNAME':<20}"
        f"{'CPU %':>10}"
        f"{'MEMORY %':>12}"
    )

    print("-" * 82)

    for process in processes:
        print(
            f"{process['pid']:<10}"
            f"{process['name'][:28]:<30}"
            f"{process['username'][:18]:<20}"
            f"{process['cpu']:>9.1f}%"
            f"{process['memory']:>11.2f}%"
        )

    print("-" * 82)
    print(f"Total processes displayed: {len(processes)}")


def monitor(args):
    """Collect, filter, sort, and display process information."""

    processes = get_processes()

    filtered_processes = filter_processes(
        processes,
        keyword=args.filter
    )

    sorted_processes = sort_processes(
        filtered_processes,
        sort_by=args.sort
    )

    displayed_processes = sorted_processes[:args.limit]

    print("\nPYTHON PROCESS MONITOR")
    print("=" * 82)
    print(f"Total running processes detected: {len(processes)}")
    print(f"Matching processes: {len(filtered_processes)}")
    print(f"Sorted by: {args.sort.upper()}")

    display_processes(displayed_processes)


def main():
    parser = argparse.ArgumentParser(
        description="Process Monitor - IT System Administration Utility"
    )

    parser.add_argument(
        "-f", "--filter",
        help="Filter processes by name"
    )

    parser.add_argument(
        "-s", "--sort",
        choices=["cpu", "memory"],
        default="cpu",
        help="Sort processes by CPU or memory usage (default: cpu)"
    )

    parser.add_argument(
        "-l", "--limit",
        type=int,
        default=20,
        help="Maximum number of processes to display (default: 20)"
    )

    parser.add_argument(
        "-w", "--watch",
        action="store_true",
        help="Continuously refresh process information"
    )

    parser.add_argument(
        "-i", "--interval",
        type=float,
        default=3,
        help="Refresh interval in seconds (default: 3)"
    )

    args = parser.parse_args()

    if args.limit < 1:
        parser.error("Limit must be greater than zero.")

    if args.interval <= 0:
        parser.error("Refresh interval must be greater than zero.")

    try:
        if args.watch:
            while True:
                os.system("clear")
                print(f"Refresh interval: {args.interval} seconds")
                print("Press Ctrl+C to stop monitoring.")

                monitor(args)

                time.sleep(args.interval)

        else:
            monitor(args)

    except KeyboardInterrupt:
        print("\n\nProcess monitoring stopped.")


if __name__ == "__main__":
    main()
