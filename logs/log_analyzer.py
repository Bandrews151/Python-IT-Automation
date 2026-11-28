
#!/usr/bin/env python3

"""
Log Analyzer - IT Utility

Parses and analyzes log files to identify events by severity and keyword.
Supports filtering log entries, generating summary statistics, identifying
unparsed lines, and exporting analysis reports.
"""

import argparse
import re
from collections import Counter
from datetime import datetime


SEVERITIES = ["INFO", "WARNING", "ERROR", "CRITICAL"]


def parse_log_file(file_path):
    """Read and parse log entries from a file."""

    entries = []

    log_pattern = re.compile(
        r"^(\S+\s+\S+)\s+"
        r"(INFO|WARNING|ERROR|CRITICAL)\s+"
        r"(.+)$",
        re.IGNORECASE
    )

    try:
        with open(file_path, "r", encoding="utf-8", errors="replace") as file:
            for line_number, line in enumerate(file, start=1):
                line = line.strip()

                if not line:
                    continue

                match = log_pattern.match(line)

                if match:
                    timestamp, severity, message = match.groups()

                    entries.append({
                        "line": line_number,
                        "timestamp": timestamp,
                        "severity": severity.upper(),
                        "message": message
                    })
                else:
                    entries.append({
                        "line": line_number,
                        "timestamp": "Unknown",
                        "severity": "UNPARSED",
                        "message": line
                    })

    except FileNotFoundError:
        raise FileNotFoundError(f"Log file not found: {file_path}")
    except PermissionError:
        raise PermissionError(f"Permission denied: {file_path}")
    except OSError as error:
        raise OSError(f"Unable to read log file: {error}")

    return entries


def filter_entries(entries, severity=None, keyword=None):
    """Filter log entries by severity or keyword."""

    filtered = entries

    if severity:
        filtered = [
            entry for entry in filtered
            if entry["severity"] == severity.upper()
        ]

    if keyword:
        filtered = [
            entry for entry in filtered
            if keyword.lower() in entry["message"].lower()
        ]

    return filtered


def generate_summary(entries):
    """Generate a summary of log severity counts."""

    counts = Counter(
        entry["severity"]
        for entry in entries
    )

    print("\nLOG ANALYSIS SUMMARY")
    print("=" * 45)
    print(f"Total entries: {len(entries)}")

    for severity in SEVERITIES:
        print(f"{severity:<12}: {counts[severity]}")

    print(f"{'UNPARSED':<12}: {counts['UNPARSED']}")
    print("=" * 45)


def display_entries(entries):
    """Display matching log entries."""

    if not entries:
        print("\nNo matching log entries found.")
        return

    print("\nLOG ENTRIES")
    print("=" * 75)

    for entry in entries:
        print(
            f"[{entry['severity']:<8}] "
            f"Line {entry['line']:<5} "
            f"{entry['timestamp']} "
            f"{entry['message']}"
        )

    print("=" * 75)


def export_report(file_path, entries, output_path, summary_only=False):
    """Export log analysis results to a text report."""

    counts = Counter(
        entry["severity"]
        for entry in entries
    )

    with open(output_path, "w", encoding="utf-8") as report:
        report.write("PYTHON LOG ANALYSIS REPORT\n")
        report.write("=" * 50 + "\n")
        report.write(f"Source file: {file_path}\n")
        report.write(
            f"Analysis time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
        )
        report.write(f"Total entries: {len(entries)}\n\n")

        report.write("SEVERITY SUMMARY\n")
        report.write("-" * 30 + "\n")

        for severity in SEVERITIES:
            report.write(f"{severity:<12}: {counts[severity]}\n")

        report.write(f"{'UNPARSED':<12}: {counts['UNPARSED']}\n")

        if not summary_only:
            report.write("\nLOG ENTRIES\n")
            report.write("=" * 75 + "\n")

            for entry in entries:
                report.write(
                    f"[{entry['severity']:<8}] "
                    f"Line {entry['line']:<5} "
                    f"{entry['timestamp']} "
                    f"{entry['message']}\n"
                )


def main():
    parser = argparse.ArgumentParser(
        description="Log Analyzer - IT Troubleshooting Utility"
    )

    parser.add_argument(
        "file",
        help="Path to the log file"
    )

    parser.add_argument(
        "-s", "--severity",
        choices=["INFO", "WARNING", "ERROR", "CRITICAL"],
        help="Filter entries by severity"
    )

    parser.add_argument(
        "-k", "--keyword",
        help="Search log messages for a keyword"
    )

    parser.add_argument(
        "--summary-only",
        action="store_true",
        help="Display only the severity summary"
    )

    parser.add_argument(
        "-o", "--output",
        help="Save analysis results to a text report"
    )

    args = parser.parse_args()

    try:
        entries = parse_log_file(args.file)
    except (FileNotFoundError, PermissionError, OSError) as error:
        parser.error(str(error))

    filtered_entries = filter_entries(
        entries,
        severity=args.severity,
        keyword=args.keyword
    )

    print("\nPYTHON LOG ANALYZER")
    print("-" * 45)
    print(f"File: {args.file}")
    print(f"Analysis time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

    generate_summary(filtered_entries)

    if args.output:
        try:
            export_report(
                args.file,
                filtered_entries,
                args.output,
                args.summary_only
            )
            print(f"\nReport successfully saved to: {args.output}")
        except OSError as error:
            parser.error(f"Unable to write report: {error}")

    if not args.summary_only:
        display_entries(filtered_entries)


if __name__ == "__main__":
    main()
