# ATA Cyber Check

Lightweight Python CLI tool for authorized perimeter checks: open port inspection, HTTP security header validation, and TLS certificate expiration reporting.

## Features
- Checks basic exposed TCP ports on a target host
- Inspects HTTP security headers (`Strict-Transport-Security`, `Content-Security-Policy`, `X-Frame-Options`, `X-Content-Type-Options`)
- Reports TLS certificate validity and days until expiration
- Fast, scriptable CLI output designed for quick triage

## Requirements
- Python 3.8+ (uses standard library only)

## Usage
```bash
python ata_check.py --target example.com
