# Threat Model — Wi-Fi Security Assessment (CS353 Group 06)

## Scope and authorization

Assessment was limited to the group's own authorized lab/home network: one
Huawei K562e-10 AP/router, a Windows 11 host, and an Ubuntu virtual machine
running TShark/Wireshark. No nearby, campus, or third-party networks were
tested. No password cracking, deauthentication, or monitor-mode capture was
performed. Passphrase examples are synthetic.

## Assets

- Wi-Fi passphrase (WPA2-PSK) and the derived PMK/PTK session keys.
- Router administration credentials and management session.
- Traffic confidentiality/integrity for connected clients (DNS, HTTP, TLS).
- Availability of the WLAN (both bands).

## Threat actors and attacks considered

| Threat | How it works | Relevant defence |
|---|---|---|
| Passive eavesdropper | Captures 802.11 frames; if a four-way handshake is captured, guesses the passphrase offline against the MIC | Long random passphrase; WPA3-SAE where available |
| Offline passphrase guessing | PMK = PBKDF2(passphrase, SSID, 4096 iterations); each guess is cheap to test once a handshake is known | Passphrase length/entropy; unique SSID is not a secret but salts the PMK |
| Rogue AP / evil twin | Attacker AP with same SSID lures clients; harvests credentials or traffic | Client awareness; WPA3; enterprise 802.1X where available |
| Management-plane attacker | Reaches router admin over unencrypted HTTP; reads/steals session data, changes settings | HTTPS admin, disable remote admin, strong separate admin password, firmware updates |
| WPS PIN attack | WPS registrar PIN can be brute-forced on vulnerable APs | Disable WPS |
| Legacy-mode downgrade | Mixed WPA/WPA2 or TKIP modes weaken the WLAN to the weakest client | WPA2-AES (CCMP) only, or WPA3; disable legacy modes |

## Observed in this lab

- WPA2-PSK selected on 2.4 GHz and 5 GHz (good), with legacy/mixed modes still
  offered in the UI (avoid). WPA3-SAE options visible (upgrade path).
- **Key finding:** router management over plain HTTP was readable in Wireshark
  (GET/200 OK and session-cookie data visible in Follow HTTP Stream). This is a
  management-plane, application-layer exposure — not a WPA2 encryption break.
- MAC filtering Off; treated as a non-control (spoofable), not a finding by
  itself.

## Out of scope / not tested

Monitor-mode 802.11 capture and handshake decoding, passphrase cracking,
deauthentication, rogue-AP deployment, and any third-party network. See
`handshake_capture_guide.md` for the planned own-lab handshake capture.
