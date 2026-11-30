# Python IT Automation

A collection of Python-based utilities designed to automate common IT support, system administration, network diagnostics, and troubleshooting tasks.

This project serves as a practical development portfolio focused on building reusable automation tools, strengthening Python programming skills, and applying programming concepts to real-world IT operations.

Each utility is developed around a practical administrative or troubleshooting use case, with an emphasis on functionality, input validation, error handling, and maintainable code.

---

## Project Objectives

- Develop practical Python programming and scripting skills.
- Automate repetitive IT support and system administration tasks.
- Explore network diagnostics, connectivity, and troubleshooting.
- Build utilities for system monitoring and operational awareness.
- Apply programming concepts to real-world IT scenarios.
- Develop reusable tools with clear documentation and error handling.
- Maintain a growing portfolio of practical IT automation projects.

---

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
├── tests/
│   └── sample.log
├── .gitignore
├── README.md
└── requirements.txt
```

---

## Available Tools

### 1. Network Diagnostics

Utilities designed to assist with network connectivity, address resolution, and TCP port analysis.

#### DNS Lookup

**Overview**

A network diagnostic utility for resolving domain names and retrieving DNS-related information.

**Features**

- Resolve domain names through DNS.
- Retrieve IP address information associated with a hostname.
- Assist with basic DNS and name-resolution troubleshooting.

**Usage**

Run the utility:

```bash
python network/dns_lookup.py
```

Refer to the script's help menu and input prompts for additional usage information.

#### Network Ping Tester

**Overview**

A network connectivity utility designed to test communication with remote hosts and evaluate network response times.

**Features**

- Test connectivity to remote hosts.
- Measure network response times.
- Assist with identifying basic connectivity issues.
- Support network troubleshooting and diagnostics.

**Usage**

Run the utility:

```bash
python network/ping_test.py [target ip or hostname]
```

Refer to the script's help menu and input prompts for additional usage information.

#### TCP Port Scanner

**Overview**

A TCP network diagnostic utility that scans specified ports on a target host to identify open and closed TCP connections.

The scanner supports individual ports and custom port ranges, making it useful for basic network troubleshooting and authorized service discovery.

**Features**

- Scan individual TCP ports or custom port ranges.
- Resolve hostnames to IPv4 addresses.
- Identify open and closed TCP ports.
- Identify registered TCP services.
- Configure connection timeouts.
- Generate scan summary statistics.
- Validate port selections and command-line arguments.

**Usage**

Scan a local system across ports 1–1024:

```bash
python network/port_scanner.py 127.0.0.1 -p 1-1024
```

Scan a specific port:

```bash
python network/port_scanner.py 127.0.0.1 -p 8080
```

Display available options:

```bash
python network/port_scanner.py --help
```

---

### 2. System Administration

Utilities focused on system information, hardware visibility, resource monitoring, and process management.

#### System Information Collector

**Overview**

A system information utility designed to retrieve information about the host operating system and hardware environment.

**Features**

- Collect system and hardware information.
- Provide visibility into the host environment.
- Support basic system administration and troubleshooting.

**Usage**

Run the utility:

```bash
python system/system_info.py
```

#### Disk Usage Monitor

**Overview**

A system administration utility for monitoring disk utilization and identifying storage consumption.

**Features**

- Retrieve disk utilization information.
- Display storage usage and available capacity.
- Monitor disk utilization against configured thresholds.
- Assist with identifying potential storage constraints.

**Usage**

Run the utility:

```bash
python system/disk_usage.py
```

#### Process Monitor

**Overview**

A process and resource monitoring utility built with Python and `psutil`.

The utility provides visibility into running processes and helps identify applications consuming significant CPU and memory resources.

**Features**

- Enumerate currently running system processes.
- Display process IDs (PID), process names, usernames, CPU utilization, and memory utilization.
- Measure CPU usage over a sampling interval.
- Sort processes by CPU or memory consumption.
- Filter processes by name.
- Limit the number of displayed processes.
- Continuously monitor processes with configurable refresh intervals.
- Combine filtering, sorting, and display options.
- Handle inaccessible or terminated processes.
- Validate command-line arguments.
- Support graceful shutdown using `Ctrl+C`.

**Usage**

Display running processes (default: top 20 by CPU utilization):

```bash
python system/process_monitor.py
```

Sort by CPU utilization:

```bash
python system/process_monitor.py --sort cpu
```

Sort by memory utilization:

```bash
python system/process_monitor.py --sort memory
```

Filter processes by name:

```bash
python system/process_monitor.py --filter code
```

Limit displayed processes:

```bash
python system/process_monitor.py --limit 10
```

Enable continuous monitoring:

```bash
python system/process_monitor.py --watch
```

Configure the refresh interval:

```bash
python system/process_monitor.py --watch --interval 5
```

Combine filtering, sorting, and display limits:

```bash
python system/process_monitor.py --watch --interval 5 --sort memory --limit 10 --filter code
```

Press `Ctrl+C` to stop continuous monitoring.

**Command-Line Arguments**

| Argument | Description | Default |
|---|---|---|
| `-f`, `--filter` | Filter processes by name. | None |
| `-s`, `--sort` | Sort by CPU or memory utilization. | CPU |
| `-l`, `--limit` | Maximum number of processes displayed. | 20 |
| `-w`, `--watch` | Enable continuous monitoring. | Disabled |
| `-i`, `--interval` | Refresh interval in seconds. | 3 |
| `-h`, `--help` | Display available arguments. | N/A |

---

### 3. Log Analysis

Utilities designed to examine log files, identify events, and support troubleshooting and system administration workflows.

#### Log Analyzer

**Overview**

A log analysis utility that parses timestamped log entries, identifies severity levels, and provides filtering and reporting capabilities.

The utility can identify malformed entries, generate summary statistics, and export analysis results to text files.

**Features**

- Parse timestamped log entries.
- Identify INFO, WARNING, ERROR, and CRITICAL severity levels.
- Identify malformed or unrecognized log entries.
- Filter entries by severity.
- Search log messages using case-insensitive keyword matching.
- Generate summary statistics.
- Export analysis reports to text files.
- Display summary statistics without listing individual entries.

**Usage**

Analyze a log file:

```bash
python logs/log_analyzer.py tests/sample.log
```

Filter entries by severity:

```bash
python logs/log_analyzer.py tests/sample.log -s ERROR
```

Search for a keyword:

```bash
python logs/log_analyzer.py tests/sample.log -k authentication
```

Display summary statistics only:

```bash
python logs/log_analyzer.py tests/sample.log --summary-only
```

Export an analysis report:

```bash
python logs/log_analyzer.py tests/sample.log -o report.txt
```

Combine filtering and report export:

```bash
python logs/log_analyzer.py tests/sample.log -s ERROR -o error_report.txt
```

Display available options:

```bash
python logs/log_analyzer.py --help
```

**Command-Line Arguments**

| Argument | Description |
|---|---|
| `file` | Path to the log file being analyzed. |
| `-s`, `--severity` | Filter entries by severity level. |
| `-k`, `--keyword` | Search log messages using a keyword. |
| `--summary-only` | Display summary statistics without individual entries. |
| `-o`, `--output` | Export analysis results to a text file. |
| `-h`, `--help` | Display available arguments. |

---

### 4. General Utilities

Standalone tools designed to support common IT and administrative tasks.

#### IP Address Validator

**Overview**

A network utility designed to validate IP address input and distinguish between IPv4 and IPv6 address formats.

**Features**

- Validate IPv4 addresses.
- Validate IPv6 addresses.
- Identify supported IP address formats.
- Support basic network input validation.

**Usage**

Run the utility:

```bash
python utilities/ip_validator.py
```

#### Password Generator

**Overview**

A secure password generation utility built with Python's `secrets` module.

The generator creates randomized passwords using configurable character categories and cryptographically secure random selection.

**Features**

- Generate passwords with a configurable length.
- Support uppercase and lowercase letters.
- Include numeric characters and special symbols.
- Exclude individual character categories through command-line options.
- Guarantee at least one character from each selected category.
- Randomize character positions.
- Use cryptographically secure random generation.
- Validate password length and character selection.

**Usage**

Generate a default 16-character password:

```bash
python utilities/password_generator.py
```

Generate a 24-character password:

```bash
python utilities/password_generator.py --length 24
```

Generate a password without special characters:

```bash
python utilities/password_generator.py --length 20 --no-symbols
```

Generate a password using lowercase letters and symbols only:

```bash
python utilities/password_generator.py --length 20 --no-uppercase --no-digits
```

Display available options:

```bash
python utilities/password_generator.py --help
```

**Command-Line Arguments**

| Argument | Description | Default |
|---|---|---|
| `-l`, `--length` | Specify the generated password length. | 16 |
| `--no-uppercase` | Exclude uppercase letters. | Disabled |
| `--no-lowercase` | Exclude lowercase letters. | Disabled |
| `--no-digits` | Exclude numeric characters. | Disabled |
| `--no-symbols` | Exclude special characters. | Disabled |
| `-h`, `--help` | Display available arguments. | N/A |

---

## Technologies & Concepts

**Primary Language**

- Python 3

**Libraries & Modules**

- Python Standard Library
- `argparse`
- `socket`
- `ipaddress`
- `secrets`
- `string`
- `psutil`

**Technical Areas**

- Linux system administration
- TCP/IP networking
- DNS resolution
- Network diagnostics
- TCP port scanning
- CPU and memory monitoring
- Process management
- Disk utilization
- Log analysis
- Password generation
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

### Create a Virtual Environment

**Linux/macOS:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

**Windows:**

```powershell
python -m venv .venv
.venv\Scripts\activate
```

### Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Run a Utility

Utilities can be executed individually from the repository root.

Example:

```bash
python network/dns_lookup.py
```

For utilities with command-line arguments, use the `--help` option to review available functionality.

---

## Development Approach

Utilities are developed and refined through an iterative workflow:

1. Identify a practical IT administration or troubleshooting use case.
2. Develop a Python-based solution.
3. Test functionality using controlled environments.
4. Implement input validation and error handling.
5. Document functionality and usage.
6. Maintain version control through Git and GitHub.
7. Refine and improve existing utilities as development progresses.

The repository will continue to evolve as additional utilities, features, and improvements are introduced.

---

## Disclaimer

This repository is intended for educational purposes, personal development, and authorized IT administration.

Network diagnostic and scanning utilities should only be used against systems and networks that you own or have explicit permission to assess.

---

## Author

**Brandon Andrews**

GitHub: [@Bandrews151](https://github.com/Bandrews151)