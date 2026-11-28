
# Python IT Automation

A collection of Python-based utilities designed to automate common IT support, system administration, network diagnostics, and troubleshooting tasks.

This project serves as a practical development portfolio focused on building reusable automation tools, strengthening Python programming skills, and exploring real-world IT operations scenarios.

Rather than focusing exclusively on theoretical exercises, each utility is developed around a practical administrative or troubleshooting use case.

---

## Project Objectives

- Develop practical Python programming and scripting skills.
- Automate repetitive IT support and system administration tasks.
- Explore network diagnostics, connectivity, and troubleshooting.
- Build utilities for system monitoring and operational awareness.
- Apply programming concepts to real-world IT scenarios.
- Maintain a growing collection of reusable, documented tools.

## Repository Structure

```text
Python-IT-Automation/
├── network/
│   ├── dns_lookup.py
│   ├── ping_test.py
│   └── port_scanner.py
├── system/
│   ├── disk_usage.py
│   ├── process_monitor.py
│   └── system_info.py
├── logs/
│   └── log_analyzer.py
├── utilities/
│   ├── ip_validator.py
│   └── password_generator.py
├── .gitignore
├── README.md
└── requirements.txt
```

## Available Tools

### Network Diagnostics

Tools designed to assist with network connectivity, address resolution, and basic network security assessments.

| Utility | Description |
|---|---|
| DNS Lookup | Retrieves DNS information and resolves domain names. |
| Network Ping Tester | Tests network connectivity and measures response times. |
| TCP Port Scanner | Scans TCP ports to identify open services and connection states. |

#### TCP Port Scanner

Features:
- Scan individual ports or custom port ranges.
- Resolve hostnames to IPv4 addresses.
- Identify open and closed TCP ports.
- Identify registered TCP services.
- Configure connection timeouts.
- Generate scan summary statistics.

Example:

```bash
python3 network/port_scanner.py 127.0.0.1 -p 1-1024
```

### System Administration

Utilities focused on system information, resource monitoring, and process management.

| Utility | Description |
|---|---|
| System Information Collector | Retrieves system and hardware information. |
| Disk Usage Monitor | Monitors disk utilization and storage thresholds. |
| Process Monitor | Provides visibility into running system processes. |

### Log Analysis

Tools for examining system logs and supporting troubleshooting workflows.

| Utility | Description |
|---|---|
| Log Analyzer | Parses timestamped log entries, identifies severity levels, filters results by severity or keyword, generates summary statistics, identifies malformed entries, and exports analysis reports to text files. |

**Example Usage:**

Analyze a log file:

    python3 logs/log_analyzer.py tests/sample.log

Filter by severity:

    python3 logs/log_analyzer.py tests/sample.log -s ERROR

Search for a keyword:

    python3 logs/log_analyzer.py tests/sample.log -k authentication

Display summary only:

    python3 logs/log_analyzer.py tests/sample.log --summary-only

Export an analysis report:

    python3 logs/log_analyzer.py tests/sample.log -o report.txt

### General Utilities

Standalone tools designed for common IT and administrative tasks.

| Utility | Description |
|---|---|
| IP Address Validator | Validates IPv4 and IPv6 addresses. |
| Password Generator | Generates randomized passwords. |

---

## Technologies & Concepts

**Primary Language**
- Python 3

**Libraries & Modules**
- Standard Python library
- Socket programming
- Argument parsing
- System and process monitoring libraries

**Technical Areas**
- Linux system administration
- TCP/IP networking
- DNS resolution
- Network diagnostics
- Resource monitoring
- Log analysis
- Automation and scripting
- Input validation and error handling

---

## Installation

### Prerequisites

- Python 3.10 or newer
- Git
- Linux, Windows, or macOS

### Clone the Repository

```bash
git clone https://github.com/Bandrews151/Python-IT-Automation.git
```

### Navigate to the Project

```bash
cd Python-IT-Automation
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run a Utility

Utilities can be executed individually from the repository root.

Example:

```bash
python3 network/dns_lookup.py
```

Refer to individual scripts for available arguments and usage instructions.

---

## Development Approach

Utilities are developed and refined through an iterative workflow:

1. Identify a practical IT administration or troubleshooting use case.
2. Develop a Python-based solution.
3. Test functionality using controlled environments.
4. Implement input validation and error handling.
5. Document functionality and usage.
6. Maintain version control through Git and GitHub.

The repository will continue to evolve as additional utilities and functionality are introduced.

---

## Disclaimer

This repository is intended for educational purposes, personal development, and authorized IT administration.

Network diagnostic and scanning utilities should only be used against systems and networks that you own or have explicit permission to assess.

---

## Author

**Brandon Andrews**

GitHub: [@Bandrews151](https://github.com/Bandrews151)

