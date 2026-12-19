# CS353 Group 6 — Wi-Fi Security Assessment and WPA2 Security Analysis

**Course:** CS 353 Information Security · **Institute:** NUST Balochistan Campus · **Term:** Fall 2026 (3rd semester)
**Instructor:** Mr. Ubaid Ullah · **Lab Engineer:** Engr. Muhammad Abid Hussain
**Group 06 (2 members):** Muhammad Hassan (Group Leader, CMS ID 560882) and Muhammad Ilyas

## Who did what

- **Muhammad Hassan (Group Leader)** — problem statement and objectives,
  WPA2/four-way-handshake theory, router configuration checks, the frontend
  dashboard (live demo), Wireshark traffic analysis, synthetic passphrase
  comparison, recommendations and conclusion.
- **Muhammad Ilyas** — lab/Cisco topology, IP addressing and gateway checks,
  connectivity testing, threat model, TShark protocol-hierarchy/DNS
  statistics, secure AP checklist, limitations and future work.

The 18-slide presentation is presented by the same two members.

## Overview

This project assesses the security configuration of an authorized home/lab wireless
network (Huawei K562e-10 access point/router) and analyses WPA2-PSK security. The
group reviewed the AP configuration on both bands (2.4 GHz and 5 GHz, WPA2-PSK
selected), verified connectivity from Windows 11 and an Ubuntu virtual machine,
analysed captured traffic with TShark/Wireshark (protocol hierarchy, DNS
statistics, DNS/HTTP display filters), and identified the key finding: the router
management interface was reachable over **unencrypted HTTP**, so management traffic
(including session-cookie data) was readable in a Wireshark Follow HTTP Stream
view. That is an application-layer management-plane risk; it is not a break of
WPA2 over-the-air encryption.

The repository also contains a small **local assessment dashboard** (Python
standard library only, no installation needed) that checks the management
exposure of a router on your own lab network, plus a secure-configuration
checklist, a synthetic passphrase-strength comparator, an interactive WPA2
four-way handshake simulator (labelled simulation), and a Wireshark CSV importer.

## Safety scope (read first)

- Use the dashboard and every command in this repo **only** on a network you own
  or have explicit permission to test (your own lab/home router).
- The backend accepts **private (RFC1918) and loopback IP addresses only** and
  rejects public IPs and hostnames. It never tries to log in, never sends
  credentials, and opens one short connection per checked port.
- Use **synthetic passphrases only** in the comparator. Never type your real
  Wi-Fi or admin password into any tool, screenshot, or document.
- No monitor-mode capture, WPA2 handshake capture, password cracking, or testing
  of nearby/campus networks was performed for this project. The handshake is
  explained and simulated; `docs/handshake_capture_guide.md` gives the exact
  steps for capturing one from your own test AP as future lab work.

## Repository layout

| Path | Contents |
|---|---|
| `src/server.py` | Local backend (Python standard library only) |
| `src/dashboard.html` | Offline dashboard served by the backend (no external assets) |
| `config/` | Configuration notes (no secrets; see `.env.example`) |
| `data/sample_wireshark_export.csv` | Synthetic Wireshark-style CSV for the importer demo |
| `tests/test_server.py` | Unit tests (IP validation, risk scoring, entropy, CSV parsing) |
| `docs/` | Threat model, secure AP checklist, handshake capture guide |
| `results/` | Redacted evidence screenshots and diagrams used in the report |
| `scripts/` | `run_demo.bat` (Windows) and `run_demo.sh` (Linux/macOS) |
| `presentation/` | 18-slide presentation (PPTX + PDF, presented by the 2 group members) and demo/viva script |
| `report/` | 12-page report (editable DOCX + print-ready PDF) |

## Run the dashboard

Requirements: Python 3.9+ (standard library only — nothing to install).

```bash
python src/server.py
# then open http://127.0.0.1:8000 in your browser
```

On Windows you can double-click `scripts/run_demo.bat`; on Linux/macOS run
`bash scripts/run_demo.sh`. To use a different port: `PORT=8080 python src/server.py`
(Linux/macOS) or `set PORT=8080` then run (Windows cmd).

In the dashboard: enter your own router's private IP (for example `192.168.1.1`),
tick the authorization confirmation, and run the assessment. A browser-only HTML
page cannot scan a router (browsers block raw sockets and cross-origin reads),
which is why this small local backend exists; it runs only on your machine and
binds to `127.0.0.1`.

## Run the tests

```bash
python -m unittest discover -s tests -v
```

## Key findings (summary)

1. WPA2-PSK was selected on both 2.4 GHz and 5 GHz bands; mixed/legacy modes
   (WPA/WPA2-PSK, WPA-PSK, OPEN) were available options and should stay unused.
   WPA3-SAE / transition options were visible in the router UI and are the
   preferred upgrade where clients support them.
2. Router administration over plain HTTP was readable in Wireshark — the main
   finding. Prefer HTTPS administration and disable remote administration.
3. MAC whitelist/blacklist filtering was Off; MAC filtering is not a real
   security control (addresses are spoofable) and is not a substitute for
   WPA2-AES/WPA3 with a strong passphrase.
4. Connectivity and traffic analysis (ping 4/4, 0% loss; protocol hierarchy with
   DNS/TLS/QUIC/ARP) confirmed a working lab setup for the assessment.

Full detail, methodology, limitations, and references are in
`report/CS353_Group6_WiFi_Security_Report.pdf`.

## Limitations

No WPA2 four-way handshake was captured (no monitor-mode adapter evidence in
this phase), so handshake analysis is explanation + simulation, clearly
labelled. Results describe one lab AP and should not be generalised to other
networks.

## GitHub status (honest)

The public GitHub repository `cs353-infosec-group6` exists, but so far only
the root files have been uploaded. The project folders and the `v1.0`
release are **still pending upload** — this local tree is the complete copy
until that is done.

Upload checklist:

- [ ] Upload the project folders: `src/`, `docs/`, `config/`, `data/`,
      `tests/`, `scripts/`, `results/`, `presentation/`, `report/`
- [ ] Confirm this README and `LICENSE` on GitHub match the local copies
      (2 members: Muhammad Hassan, Group Leader, and Muhammad Ilyas)
- [ ] Create the `v1.0` release once the folders are up

## License

MIT — see `LICENSE`.
