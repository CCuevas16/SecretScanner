import argparse
import re
from pathlib import Path
import logging

logging.basicConfig(filename="scan.log", level=logging.INFO)

patterns = {
    "Password": r"(?i)password\s*=\s*['\"].+['\"]",
    "API Key": r"(?i)api[_-]?key\s*=\s*['\"].+['\"]",
    "Token": r"(?i)token\s*=\s*['\"].+['\"]",
    "Private Key": r"-----BEGIN .*PRIVATE KEY-----"
}

def scan_file(file):
    with open(file, "r", errors="ignore") as f:
        for line_num, line in enumerate(f, 1):
            for name, pattern in patterns.items():
                if re.search(pattern, line):
                    print(f"{file} -- Line {line_num} -- {name} -- {line.strip()}")

def scan_path(path):
    path = Path(path)

    if path.is_file():
        scan_file(path)
    elif path.is_dir():
        for file in path.rglob("*"):
            if file.is_file():
                scan_file(file)
    else:
        print("Invalid path")

def main():
    parser = argparse.ArgumentParser(description="secret scanner")
    parser.add_argument("path", help="File or folder to scan")
    args = parser.parse_args()

    logging.info(f"Scanning {args.path}")
    scan_path(args.path)
    logging.info("Scan complete")

if __name__ == "__main__":
    main()