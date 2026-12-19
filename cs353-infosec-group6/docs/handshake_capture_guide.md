# Capturing a WPA2 Four-Way Handshake From Your Own Test AP (Pending Lab Step)

Status: **not yet captured** in this project phase. The report explains the
handshake and the dashboard simulates it; this guide is the exact procedure for
the group to produce real annotated evidence from their **own** test AP.

## Safety

- Only capture traffic from your own AP and your own client device.
- Use a **synthetic test passphrase** on a temporary test SSID, then remove it.
- Do not deauthenticate other users or capture on campus/nearby networks.
- Redact SSID suffixes, MAC addresses, and any cookie/password material before
  putting screenshots in a report or repository. Never commit raw captures
  containing personal traffic.

## Requirements

- Wi-Fi adapter that supports monitor mode (many built-in laptop adapters and
  most VM-virtualised adapters do not; a USB adapter with monitor-mode support
  is typical). A virtual machine usually sees a virtual Ethernet interface, not
  raw 802.11 — capture on the host OS or pass the USB adapter through.
- Wireshark/tshark with 802.11 decryption preferences available.

## Steps

1. Create a temporary test SSID on your own AP: WPA2-PSK (AES), synthetic
   passphrase, 2.4 GHz, fixed channel (note the channel).
2. Put the capture adapter in monitor mode and set it to the same channel
   (Linux example: `sudo iw dev wlan0 set type monitor` after bringing the
   interface down/up as your driver requires; or use Wireshark's capture
   options where supported).
3. Start a Wireshark capture on the monitor interface.
4. Connect your own phone/laptop to the test SSID (this triggers the four-way
   handshake). Disconnect/reconnect once if needed.
5. Stop the capture. Apply display filter: `eapol`
6. You should see four EAPOL-Key messages between AP (authenticator) and client
   (supplicant): (1) ANonce, (2) SNonce + MIC, (3) GTK + MIC, (4) ACK + MIC.
   Annotate each message, the Replay Counter, and the MIC fields.
7. Optionally, in Wireshark: Edit > Preferences > Protocols > IEEE 802.11 >
   Decryption Keys, add `wpa-pwd` with your synthetic passphrase and test SSID,
   and confirm the capture decrypts — proving the PMK/PTK derivation concept.
   Do this only with the synthetic test passphrase.
8. Save a redacted screenshot of the four messages for the report appendix and
   replace the pending-evidence placeholder. Delete the test SSID afterwards.

## What to write up

- PMK = PBKDF2(passphrase, SSID, 4096 iterations, 256-bit output).
- PTK is derived from PMK + ANonce + SNonce + AP MAC + client MAC.
- The MIC in message 2 lets an attacker who captured the handshake test
  passphrase guesses **offline** — which is why passphrase length matters and
  why WPA3-SAE (resistant to offline guessing) is preferred.
