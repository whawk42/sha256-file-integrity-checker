# SHA-256 File Integrity Checker

## Project Overview

A Python-based defensive cybersecurity tool designed to detect file modifications by comparing SHA-256 hashes against trusted baseline hashes.

This project demonstrates practical skills in file integrity monitoring, security automation, cryptographic hashing, and security event logging.

## Features

- SHA-256 file hashing
- File modification detection
- JSON-based baseline storage
- Multiple-file integrity verification
- Input validation and exception handling
- Timestamped security event logging

## Technologies Used

- Python
- PowerShell
- JSON
- Visual Studio Code
- Git and GitHub

## Usage

1. Open a terminal in the project directory.
2. Run `python integrity_checker.py`.
3. Enter the name of a registered file, such as `test.txt`.
4. Review the integrity verification result.
5. Review `integrity.log` for recorded security events.

## Testing

The following scenarios were successfully tested:

- Unmodified files
- Modified files
- Missing files
- Missing baseline files
- Invalid baseline hashes
- Invalid JSON formatting and structure
- Unregistered files
- Multiple registered files

## Security Limitations

This tool performs on-demand integrity verification rather than continuous monitoring. Baseline hashes and log files must be protected against unauthorized modification in a production environment.

## Purpose

Developed as a hands-on cybersecurity portfolio project to demonstrate foundational defensive security and Python programming skills.