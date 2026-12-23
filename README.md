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
```

On Windows PowerShell:
```powershell
py .\ata_check.py --target example.com
```

## Example Output
*(Illustrative output format; see `ata_check.py` for exact checks)*

```text
=== ATA CYBER CHECK: example.com ===
[Ports]     80/tcp OPEN | 443/tcp OPEN
[TLS]       Valid (expires in 64 days)
[Headers]   Present: X-Content-Type-Options
[Headers]   Missing: Strict-Transport-Security, Content-Security-Policy, X-Frame-Options
```

## Why It Matters (SOC / Blue Team)
Provides fast attack-surface visibility and helps L1 analysts quickly identify misconfigured web assets, exposed services, or expiring TLS certificates during routine triage.

## Disclaimer
For authorized testing and educational purposes only.
