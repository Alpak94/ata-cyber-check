import argparse
import json
import socket
import ssl
from datetime import datetime, timezone
from urllib.request import urlopen


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--target", default="example.com")
    args = p.parse_args()
    host = args.target.replace("https://", "").replace("http://", "").split("/")[0]

    ports = []
    for port in (80, 443, 22, 8080):
        try:
            with socket.create_connection((host, port), timeout=1.5):
                ports.append(port)
        except Exception:
            pass

    headers = {}
    missing = []
    try:
        with urlopen(f"https://{host}", timeout=4) as r:
            for h in ("Strict-Transport-Security", "Content-Security-Policy", "X-Frame-Options", "X-Content-Type-Options"):
                if h in r.headers:
                    headers[h] = r.headers[h]
                else:
                    missing.append(h)
    except Exception as e:
        headers["error"] = str(e)

    tls = {}
    try:
        ctx = ssl.create_default_context()
        with socket.create_connection((host, 443), timeout=3) as s:
            with ctx.wrap_socket(s, server_hostname=host) as ss:
                cert = ss.getpeercert()
                exp = datetime.strptime(cert["notAfter"], "%b %d %H:%M:%S %Y %Z").replace(tzinfo=timezone.utc)
                tls = {"version": ss.version(), "days_left": (exp - datetime.now(timezone.utc)).days}
    except Exception as e:
        tls["error"] = str(e)

    report = {"target": host, "open_ports": ports, "headers": headers, "missing_headers": missing, "tls": tls}
    print(json.dumps(report, indent=2))
    with open("report.json", "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2)


if __name__ == "__main__":
    main()
