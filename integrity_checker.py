"""
SHA-256 File Integrity Checker

A cybersecurity tool that verifies file integrity using
SHA-256 hashes, JSON baseline storage, and security event logging.

Developed as a defensive cybersecurity portfolio project.
"""

import hashlib
import json
import logging
from pathlib import Path

logging.basicConfig(
    filename=Path(__file__).parent / "integrity.log",
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)
json_path = Path(__file__).parent / "baselines.json"

try:
    baselines = json.loads(json_path.read_text())
except FileNotFoundError:
    print("ERROR: JSON baseline file is missing.")
    logging.error("JSON baseline file is missing.")
    exit(1)
except json.JSONDecodeError:
    print("ERROR: Invalid JSON format.")
    logging.error("Invalid JSON format.")
    exit(1)

if not isinstance(baselines, dict):
    print("ERROR: Invalid baseline structure.")
    logging.error("Invalid baseline structure.")
    exit(1)

file_name = input("Enter the file name: ")

if file_name not in baselines:
    print("ERROR: No baseline exists for this file.")
    logging.error(f"No baseline exists for: {file_name}")
    exit(1)

baseline_hash = baselines[file_name]

if not isinstance(baseline_hash, str) or len(baseline_hash) != 64 or any(c not in "0123456789abcdef" for c in baseline_hash.lower()):
    print("ERROR: Invalid baseline hash.")
    logging.error(f"Invalid baseline hash: {file_name}")
    exit(1)

baseline_hash = baseline_hash.lower()
file_path = Path(__file__).parent / file_name

try:
    with open(file_path, "rb") as file:
        file_data = file.read()
except FileNotFoundError:
    print("ERROR: File does not exist.")
    logging.error(f"File not found: {file_name}")
    exit(1)


hash_value = hashlib.sha256(file_data).hexdigest()

if hash_value == baseline_hash:
    print("File integrity verified. No changes detected.")
    logging.info(f"File integrity verified: {file_name}")   
else:
    print("WARNING: File has been modified!")
    logging.warning(f"File modification detected: {file_name}")