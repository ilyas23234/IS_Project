# Secure AP Configuration Checklist (CS353 Group 06)

Apply on your own router only. Tick items in the dashboard checklist to track
progress; verify each setting in the router UI after changing it.

| # | Setting | Recommended state | Why |
|---|---|---|---|
| 1 | Encryption mode | WPA3-SAE if all clients support it; otherwise WPA2-PSK with AES/CCMP only | SAE resists offline guessing; TKIP/legacy modes are weak |
| 2 | Mixed/legacy modes | Disable WPA/WPA2 mixed, WPA-PSK, OPEN | WLAN is only as strong as its weakest allowed mode |
| 3 | Wi-Fi passphrase | Long, unique, synthetic-tested strength (4+ random words or 16+ random chars) | Captured handshake enables offline guessing; length is the defence |
| 4 | Admin password | Strong and different from the Wi-Fi passphrase; change any default | Management plane controls the whole network |
| 5 | WPS | Disabled (PIN and push-button if unused) | WPS PIN brute-force history |
| 6 | Firmware | Latest vendor firmware; check regularly | Patches known AP vulnerabilities |
| 7 | Admin interface | HTTPS only where available; plain HTTP admin disabled or LAN-only | HTTP admin exposes session data (this project's key finding) |
| 8 | Remote administration | Disabled unless explicitly required | Internet-facing admin is a high-value target |
| 9 | Guest network | Separate SSID with client/guest isolation for visitors/IoT | Limits lateral movement to trusted devices |
| 10 | Client review | Periodically review connected clients; remove unknown devices | Detects passphrase leakage |
| 11 | Unused services | Disable Telnet, unused UPnP/port forwards, unused bands/SSIDs | Smaller attack surface |
| 12 | MAC filtering | Optional extra layer only — never rely on it | MAC addresses are visible and spoofable |

Note: in the assessed lab, WPS state and firmware version were not visible in
the collected evidence, so items 5 and 6 are "verify" actions rather than
confirmed findings.
