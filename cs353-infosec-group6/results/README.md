# Results

- `evidence/` — the 10 evidence screenshots used in the report, after
  redaction (session-cookie value, SSID suffixes, MAC/IPv6 addresses, personal
  username/paths and browser tabs covered or cropped). Originals are not
  included.
- `diagrams/` — lab topology diagram and WPA2 four-way handshake explanation
  diagram (explanation, not a capture).

Key result: WPA2-PSK on both bands; connectivity verified (ping 4/4, 0% loss);
TShark protocol hierarchy/DNS statistics collected; router management over
unencrypted HTTP readable in Wireshark (main finding). No handshake capture,
monitor-mode capture, or cracking was performed — see
`../docs/handshake_capture_guide.md`.
