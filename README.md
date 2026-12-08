# File Integrity Monitoring System

## Project Overview

The File Integrity Monitoring System is a Python-based cybersecurity project that detects unauthorized changes to files using the SHA-256 cryptographic hashing algorithm.

It calculates file hashes and compares them with previously stored baseline hashes to identify modifications, new files, and missing files.

## Features

- SHA-256 hash generation
- Multiple-file monitoring
- Baseline hash storage using JSON
- Unauthorized file modification detection
- Missing file detection
- New file detection
- Security alerts
- Automatic event logging
- Scan summary with SAFE and WARNING status

## Technologies Used

- Python
- hashlib
- JSON
- OS module
- datetime module

## Project Structure

```text
FileIntegrityMonitor/
├── main.py
├── sample.txt
├── important.txt
├── notes.txt
├── hashes.json
├── activity.log
├── README.md
└── .gitignore
```

## How to Run

1. Install Python.
2. Open the project folder in VS Code.
3. Open the terminal.
4. Execute:

```bash
python main.py
```

## How It Works

1. The program calculates SHA-256 hashes for monitored files.
2. It stores the original hashes in `hashes.json`.
3. During subsequent scans, it calculates current hashes.
4. It compares current hashes with the stored baseline.
5. It identifies safe, modified, new, and missing files.
6. It records security events in `activity.log`.

## Learning Outcomes

- Understanding cryptographic hashing
- Learning file integrity verification
- Understanding baseline monitoring
- Detecting unauthorized file changes
- Working with Python file handling and JSON

## Security Disclaimer

This is an educational cybersecurity project. The baseline hashes and activity logs are stored locally. An attacker with sufficient access could modify these files, so this project is not a tamper-proof enterprise security solution.

## Screenshots

### 1. Safe File Detection

All monitored files match their original SHA-256 hashes.

![Safe Status](screenshots/safe-status.jpg)

### 2. Modified File Detection

The system detects unauthorized file modifications by comparing current hashes with the stored baseline.

![Modified File](screenshots/modified-file.jpg)
