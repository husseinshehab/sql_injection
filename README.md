# Vaccine - SQL Injection Detection Tool

Vaccine is a Python-based SQL injection detection tool that supports both error-based and union-based SQL injection techniques for MySQL and MSSQL databases.

## Features

- Detects SQL injection vulnerabilities
- Supports both GET and POST methods
- Identifies database type (MySQL/MSSQL)
- Extracts:
  - Database names
  - Table names
  - Column names
  - Full data dumps
- Logs all payloads and responses
- Archives findings for later analysis

## Installation

```bash
git clone https://github.com/yourusername/vaccine.git
cd vaccine
pip install -r requirements.txt
```

## Usage

```bash
python vaccine.py <target_url> [options]
```

### Options

- `-X <METHOD>`: HTTP method to use (GET/POST), default: GET
- `-o <FILE>`: Archive file to store results, default: archive.json

### Examples

1. Basic GET testing:
```bash
python vaccine.py "http://example.com/page?id=1"
```

2. POST testing with custom archive:
```bash
python vaccine.py "http://example.com/login" -X POST -o results.json
```

## Payload Customization

Edit `payloads.py` to add or modify payloads for different database types.

## Output

All findings are saved in the archive file (default: archive.json) containing:
- Tested payloads
- Server responses
- Extracted data
- Timestamps
