#!/usr/bin/env python3
"""
CS 353 Information Security - Group 06
Wi-Fi Security Assessment and WPA2 Security Analysis
Local assessment backend (Python standard library only).

WHY THIS FILE EXISTS
--------------------
A web page opened in a browser cannot open raw TCP sockets, and the
browser also blocks most cross-origin requests (CORS). So the dashboard
alone cannot check whether your own router's management ports are open.
This small local server does that job instead: it runs on YOUR laptop
(127.0.0.1 only), the dashboard talks to it, and it makes a small number
of plain TCP connections to the router IP you enter.

SAFETY SCOPE (read this before the viva)
----------------------------------------
* Authorized use only: your own router or a lab network you have
  explicit permission to test. Never campus/public networks.
* Only private (RFC 1918) or loopback IP addresses are accepted.
  Public IPs, hostnames and malformed input are rejected before any
  connection is attempted.
* No login attempts, no passwords, no brute force, no exploitation.
  At most one TCP connection per checked port, plus one plain HTTP GET
  and/or one TLS handshake to read public banner information.
* Nothing is stored and nothing leaves your machine except those few
  connections to the router you named.

HOW TO RUN
----------
    python server.py            # then open http://127.0.0.1:8000
    PORT=8080 python server.py  # optional different port (Linux/macOS)
On Windows PowerShell:  $env:PORT=8080; python server.py
Stop with Ctrl+C.
"""

import csv
import io
import ipaddress
import json
import math
import os
import socket
import ssl
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

# ----------------------------------------------------------------------
# Constants
# ----------------------------------------------------------------------

# Ports we check, with a beginner-friendly label for each.
# 80/443 = web admin pages, 53 = DNS, 22 = SSH, 23 = Telnet.
PORTS_TO_CHECK = {
    80: "HTTP (web admin, unencrypted)",
    443: "HTTPS (web admin, encrypted)",
    53: "DNS",
    22: "SSH (encrypted remote shell)",
    23: "Telnet (UNENCRYPTED remote shell)",
}

CONNECT_TIMEOUT_SECONDS = 1.5   # per port; keeps total runtime bounded
HTTP_TIMEOUT_SECONDS = 2.0
TLS_TIMEOUT_SECONDS = 2.0

BASE_DIR = Path(__file__).resolve().parent          # src/
DASHBOARD_FILE = BASE_DIR / "dashboard.html"


# ----------------------------------------------------------------------
# Pure helper functions (unit-tested, no network, no server needed)
# ----------------------------------------------------------------------

def validate_target_ip(text):
    """
    Validate that `text` is a private or loopback IPv4/IPv6 address.

    Returns (True, ip_string) on success or (False, error_message).
    Hostnames are rejected on purpose: we never resolve names, so the
    tool cannot be pointed at a public site by typing its name.
    """
    if text is None or not str(text).strip():
        return False, "IP address is empty. Enter your router's private IP, e.g. 192.168.1.1."
    candidate = str(text).strip()
    try:
        ip = ipaddress.ip_address(candidate)
    except ValueError:
        return False, (
            f"'{candidate}' is not a valid IP address. "
            "Hostnames are not accepted; enter a private IP such as 192.168.1.1."
        )
    # Explicit allow-list (clearer and safer than ip.is_private, which
    # also matches documentation/reserved ranges in some Python versions):
    # RFC 1918 private IPv4, loopback, and IPv6 loopback/unique-local.
    allowed_networks = [
        ipaddress.ip_network("10.0.0.0/8"),
        ipaddress.ip_network("172.16.0.0/12"),
        ipaddress.ip_network("192.168.0.0/16"),
        ipaddress.ip_network("127.0.0.0/8"),
        ipaddress.ip_network("::1/128"),
        ipaddress.ip_network("fc00::/7"),
    ]
    if any(ip.version == net.version and ip in net for net in allowed_networks):
        return True, str(ip)
    return False, (
        f"'{candidate}' is not a private (RFC 1918) or loopback address. "
        "This tool only assesses your own/lab network, so public IPs are rejected."
    )


def check_authorization(payload):
    """
    The dashboard checkbox sends {"authorized": true}. Anything else
    (missing, false, wrong type) is refused. Returns (ok, message).
    """
    if isinstance(payload, dict) and payload.get("authorized") is True:
        return True, ""
    return False, (
        "Authorization not confirmed. Tick the box confirming you own this "
        "router or have permission to test this lab network."
    )


def estimate_passphrase_entropy(passphrase):
    """
    Rough entropy estimate in bits: length x log2(charset size).

    Charset size is estimated from which character classes appear:
    lowercase 26, uppercase 26, digits 10, symbols 32 (approx. printable
    punctuation). This is an UPPER bound that assumes random choice;
    human-chosen phrases have less real entropy. The dashboard uses the
    same formula in JavaScript so both agree.
    """
    if not passphrase:
        return {"bits": 0.0, "charset_size": 0, "classes": []}
    classes = []
    charset = 0
    if any(c.islower() for c in passphrase):
        classes.append("lowercase"); charset += 26
    if any(c.isupper() for c in passphrase):
        classes.append("uppercase"); charset += 26
    if any(c.isdigit() for c in passphrase):
        classes.append("digits"); charset += 10
    if any(not c.isalnum() and not c.isspace() for c in passphrase):
        classes.append("symbols"); charset += 32
    if any(c.isspace() for c in passphrase):
        classes.append("space"); charset += 1
    bits = len(passphrase) * math.log2(charset) if charset > 1 else 0.0
    return {"bits": round(bits, 1), "charset_size": charset, "classes": classes}


def build_findings(open_ports, http_info, tls_info):
    """
    Turn raw observations into human-readable findings with severities.
    open_ports: set/list of ints. http_info/tls_info: dict or None.
    Each finding: {"severity": ..., "title": ..., "detail": ...}
    Severities: high, medium, low, info, positive.
    """
    open_set = set(open_ports)
    findings = []

    if 23 in open_set:
        findings.append({
            "severity": "high",
            "title": "Telnet (port 23) is open",
            "detail": "Telnet sends usernames, passwords and commands in clear text. "
                      "Disable Telnet and use SSH or HTTPS instead.",
        })

    if 80 in open_set:
        redirected = bool(http_info and http_info.get("redirects_to_https"))
        if redirected:
            findings.append({
                "severity": "low",
                "title": "HTTP (port 80) redirects to HTTPS",
                "detail": "The plain-HTTP page redirects to HTTPS, which is good practice. "
                          "Ideally HTTP admin would be disabled entirely.",
            })
        else:
            findings.append({
                "severity": "high",
                "title": "Unencrypted management interface (HTTP admin reachable)",
                "detail": "The router admin page answers over plain HTTP, so anything sent "
                          "to it (including an admin password, if typed) can be read by "
                          "anyone able to observe the traffic. This matches the readable "
                          "HTTP management stream seen in our lab capture. Prefer HTTPS "
                          "admin and disable HTTP admin if the router allows it.",
            })

    if 443 in open_set:
        findings.append({
            "severity": "positive",
            "title": "HTTPS admin available (port 443)",
            "detail": "An encrypted management interface is available. Use this address "
                      "for administration. A self-signed certificate warning is normal "
                      "on home routers; verify you are on your own network before "
                      "accepting it.",
        })

    if 22 in open_set:
        findings.append({
            "severity": "low",
            "title": "SSH (port 22) is open",
            "detail": "SSH is encrypted, which is good, but any open management service "
                      "should use a strong unique password and be disabled if unused.",
        })

    if 53 in open_set:
        findings.append({
            "severity": "info",
            "title": "DNS service responding (port 53)",
            "detail": "Normal for a home router acting as the LAN DNS server. It should "
                      "not be reachable from the internet (WAN side).",
        })

    management_ports = {80, 443, 22, 23}
    if not (open_set & management_ports):
        findings.append({
            "severity": "info",
            "title": "No management ports open",
            "detail": "None of HTTP/HTTPS/SSH/Telnet answered. Either management is "
                      "disabled, the router uses a different IP, or a firewall is "
                      "filtering the connections.",
        })

    return findings


def compute_risk(open_ports, http_info=None):
    """
    Simple, documented risk score from 0 (lowest) to 100 (highest).

    Scoring (deliberately simple so it can be explained in the viva):
      +50  Telnet open            (clear-text remote shell: worst case)
      +35  HTTP admin open and NOT redirecting to HTTPS
      +10  HTTP open but redirects to HTTPS
      +10  SSH open               (encrypted, but still a login surface)
      -15  HTTPS admin available  (encrypted option exists)
    The result is clamped to 0..100 and labelled:
      0-9 Minimal, 10-29 Low, 30-59 Medium, 60-100 High.
    This is a teaching aid, not a professional risk rating.
    """
    open_set = set(open_ports)
    score = 0
    if 23 in open_set:
        score += 50
    if 80 in open_set:
        if http_info and http_info.get("redirects_to_https"):
            score += 10
        else:
            score += 35
    if 22 in open_set:
        score += 10
    if 443 in open_set:
        score -= 15
    score = max(0, min(100, score))

    if score >= 60:
        label = "High"
    elif score >= 30:
        label = "Medium"
    elif score >= 10:
        label = "Low"
    else:
        label = "Minimal"
    return {"score": score, "label": label}


def parse_wireshark_csv(text):
    """
    Parse a Wireshark-style CSV export (used by tests to validate the
    sample file; the dashboard does the same job in JavaScript).
    Returns {"total": n, "protocols": {name: count}, "top_talkers": [...]}.
    Raises ValueError with a clear message for malformed input.
    """
    reader = csv.DictReader(io.StringIO(text))
    if reader.fieldnames is None:
        raise ValueError("CSV file is empty or has no header row.")
    # Wireshark headers look like: "No.","Time","Source",... normalise them.
    fields = {name.strip().strip('"').lower(): name for name in reader.fieldnames if name}
    if "protocol" not in fields or "source" not in fields:
        raise ValueError(
            "CSV must contain Source and Protocol columns "
            "(Wireshark: File > Export Packet Dissections > As CSV)."
        )
    protocols = {}
    talkers = {}
    total = 0
    for row in reader:
        proto = (row.get(fields["protocol"]) or "").strip()
        source = (row.get(fields["source"]) or "").strip()
        if not proto and not source:
            continue  # skip blank lines
        total += 1
        if proto:
            protocols[proto] = protocols.get(proto, 0) + 1
        if source:
            talkers[source] = talkers.get(source, 0) + 1
    top = sorted(talkers.items(), key=lambda item: item[1], reverse=True)[:5]
    return {
        "total": total,
        "protocols": protocols,
        "top_talkers": [{"address": addr, "count": count} for addr, count in top],
    }


# ----------------------------------------------------------------------
# Network checks (one connection per port, short timeouts, no logins)
# ----------------------------------------------------------------------

def check_tcp_port(ip, port):
    """Try one TCP connection. Returns dict with open flag + connect ms."""
    start = time.perf_counter()
    try:
        # create_connection handles both IPv4 and IPv6 addresses.
        with socket.create_connection((ip, port), timeout=CONNECT_TIMEOUT_SECONDS):
            elapsed_ms = round((time.perf_counter() - start) * 1000, 1)
            return {"port": port, "service": PORTS_TO_CHECK[port],
                    "open": True, "connect_ms": elapsed_ms}
    except OSError:
        # Refused, timed out, or unreachable: from here we cannot reliably
        # tell "closed" from "filtered", so we honestly say "not open".
        return {"port": port, "service": PORTS_TO_CHECK[port],
                "open": False, "connect_ms": None}


def check_http(ip):
    """
    One plain HTTP GET / with NO credentials. We only read the status
    line and a few headers. We never send an Authorization header and
    never try to log in; we only note whether the router asks for auth
    (WWW-Authenticate header present) or redirects to HTTPS.
    """
    request = (
        f"GET / HTTP/1.1\r\nHost: {ip}\r\n"
        "User-Agent: CS353-Group06-Lab-Assessment/1.0\r\n"
        "Connection: close\r\n\r\n"
    )
    try:
        with socket.create_connection((ip, 80), timeout=HTTP_TIMEOUT_SECONDS) as sock:
            sock.settimeout(HTTP_TIMEOUT_SECONDS)
            sock.sendall(request.encode("ascii", "ignore"))
            raw = sock.recv(8192)  # headers are at the start; body not needed
    except OSError as exc:
        return {"reachable": False, "error": f"HTTP request failed: {exc}"}

    text = raw.decode("iso-8859-1", "replace")
    lines = text.split("\r\n")
    status_code = None
    if lines and lines[0].startswith("HTTP/"):
        parts = lines[0].split()
        if len(parts) >= 2 and parts[1].isdigit():
            status_code = int(parts[1])
    headers = {}
    for line in lines[1:]:
        if ":" in line:
            name, value = line.split(":", 1)
            headers[name.strip().lower()] = value.strip()
    location = headers.get("location", "")
    return {
        "reachable": True,
        "status_code": status_code,
        "server_header": headers.get("server"),
        "auth_challenge_present": "www-authenticate" in headers,
        "location_header": location or None,
        "redirects_to_https": location.lower().startswith("https://"),
    }


def _read_der_tlv(data, offset):
    """Read one DER tag/length/value. Returns (tag, value_bytes, next_offset)."""
    tag = data[offset]; offset += 1
    if tag & 0x1F == 0x1F:  # multi-byte tag (rare here); skip its bytes
        while data[offset] & 0x80:
            offset += 1
        offset += 1
    first_length = data[offset]; offset += 1
    if first_length & 0x80:
        count = first_length & 0x7F
        length = int.from_bytes(data[offset:offset + count], "big")
        offset += count
    else:
        length = first_length
    return tag, data[offset:offset + length], offset + length


def parse_certificate_expiry(der_bytes):
    """
    Extract the notAfter date from a DER X.509 certificate.
    Needed because getpeercert() returns {} when verification is off
    (self-signed router certs), but the raw DER is still available.
    Certificate ::= SEQUENCE { tbsCertificate SEQUENCE { [0] version,
    serial, signature, issuer, validity SEQUENCE { notBefore, notAfter } } }
    Returns an ISO-like string or None if parsing fails.
    """
    try:
        _, cert_body, _ = _read_der_tlv(der_bytes, 0)       # outer SEQUENCE
        _, tbs_body, _ = _read_der_tlv(cert_body, 0)        # tbsCertificate
        offset = 0
        tag, _, offset = _read_der_tlv(tbs_body, offset)
        if tag == 0xA0:                                     # [0] version, optional
            tag, _, offset = _read_der_tlv(tbs_body, offset)
        # tag is now serial; skip signature and issuer to reach validity.
        for _ in range(2):
            _, _, offset = _read_der_tlv(tbs_body, offset)
        _, validity_body, _ = _read_der_tlv(tbs_body, offset)
        _, _, inner = _read_der_tlv(validity_body, 0)       # notBefore
        tag, value, _ = _read_der_tlv(validity_body, inner)  # notAfter
        text = value.decode("ascii")
        if tag == 0x17:      # UTCTime: YYMMDDHHMMSSZ (YY < 50 means 20YY)
            year = 2000 + int(text[0:2]) if int(text[0:2]) < 50 else 1900 + int(text[0:2])
            rest = text[2:]
        else:                # GeneralizedTime: YYYYMMDDHHMMSSZ
            year, rest = int(text[0:4]), text[4:]
        return (f"{year:04d}-{rest[0:2]}-{rest[2:4]} "
                f"{rest[4:6]}:{rest[6:8]}:{rest[8:10]} UTC")
    except (IndexError, ValueError, UnicodeDecodeError):
        return None


def check_tls(ip):
    """
    Attempt one TLS handshake on port 443 and report the negotiated
    version and certificate expiry. Home routers normally use
    self-signed certificates, so verification is disabled ON PURPOSE
    for this read-only check: we report what we find, we do not send
    any data and we do not log in.
    """
    context = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
    context.check_hostname = False
    context.verify_mode = ssl.CERT_NONE  # see docstring: report, don't fail
    try:
        with socket.create_connection((ip, 443), timeout=TLS_TIMEOUT_SECONDS) as raw_sock:
            with context.wrap_socket(raw_sock, server_hostname=ip) as tls_sock:
                # With CERT_NONE, getpeercert() is empty, so read the raw
                # DER certificate and parse the expiry date ourselves.
                der = tls_sock.getpeercert(binary_form=True)
                return {
                    "reachable": True,
                    "tls_version": tls_sock.version(),
                    "cipher": tls_sock.cipher()[0] if tls_sock.cipher() else None,
                    "certificate_not_after": parse_certificate_expiry(der) if der else None,
                    "note": "Self-signed certificates are expected on home routers.",
                }
    except (OSError, ssl.SSLError) as exc:
        return {"reachable": False, "error": f"TLS handshake failed: {exc}"}


def run_assessment(ip):
    """Run all checks for an already-validated private IP."""
    started = time.perf_counter()
    port_results = [check_tcp_port(ip, port) for port in sorted(PORTS_TO_CHECK)]
    open_ports = [r["port"] for r in port_results if r["open"]]

    http_info = check_http(ip) if 80 in open_ports else None
    tls_info = check_tls(ip) if 443 in open_ports else None

    findings = build_findings(open_ports, http_info, tls_info)
    risk = compute_risk(open_ports, http_info)
    return {
        "ip": ip,
        "ports": port_results,
        "open_ports": open_ports,
        "http": http_info,
        "https": tls_info,
        "findings": findings,
        "risk": risk,
        "duration_seconds": round(time.perf_counter() - started, 2),
        "scope_note": "Authorized lab assessment only. No login was attempted.",
    }


# ----------------------------------------------------------------------
# HTTP server (dashboard + JSON API)
# ----------------------------------------------------------------------

class AssessmentHandler(BaseHTTPRequestHandler):
    server_version = "CS353Group06/1.0"

    # Quieter logging: one short line per request is enough for a demo.
    def log_message(self, fmt, *args):
        print(f"[{self.log_date_time_string()}] {fmt % args}")

    def _send_json(self, status, payload):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path in ("/", "/index.html"):
            try:
                body = DASHBOARD_FILE.read_bytes()
            except OSError:
                self._send_json(500, {"error": "dashboard.html not found next to server.py"})
                return
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        elif self.path == "/api/health":
            self._send_json(200, {
                "status": "ok",
                "service": "CS353 Group 06 Wi-Fi assessment backend",
                "scope": "private/lab IPs only, no login attempts",
            })
        else:
            self._send_json(404, {"error": f"Unknown path: {self.path}"})

    def do_POST(self):
        if self.path != "/api/assess":
            self._send_json(404, {"error": f"Unknown path: {self.path}"})
            return
        try:
            length = int(self.headers.get("Content-Length") or 0)
        except ValueError:
            length = 0
        raw = self.rfile.read(length) if length > 0 else b""
        try:
            payload = json.loads(raw.decode("utf-8")) if raw else {}
        except (ValueError, UnicodeDecodeError):
            self._send_json(400, {"error": "Request body must be JSON, e.g. {\"ip\": \"192.168.1.1\", \"authorized\": true}"})
            return

        ok, message = check_authorization(payload)
        if not ok:
            self._send_json(400, {"error": message})
            return
        ok, result = validate_target_ip(payload.get("ip"))
        if not ok:
            self._send_json(400, {"error": result})
            return

        # `result` is now a validated private/loopback IP string.
        self._send_json(200, run_assessment(result))


def main():
    port = int(os.environ.get("PORT", "8000"))
    # Bind to loopback only: the backend is for the presenter's laptop,
    # it must never be reachable from the rest of the network.
    server = ThreadingHTTPServer(("127.0.0.1", port), AssessmentHandler)
    print(f"CS353 Group 06 dashboard: http://127.0.0.1:{port}")
    print("Authorized lab use only. Press Ctrl+C to stop.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped.")


if __name__ == "__main__":
    main()
