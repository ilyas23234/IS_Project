# CS353 Group 6 — Demo and Viva Script

**Project:** Wi-Fi Security Assessment and WPA2 Security Analysis  
**Course:** CS 353 Information Security, NUST Balochistan Campus, Fall 2026 (3rd semester)  
**Group 06:** Zain (group leader), Muhammad Ilyas, Muhammad Hassan  
**Instructor:** Mr. Ubaid Ullah  |  **Lab Engineer:** Engr. Muhammad Abid Hussain

> Safety: authorised isolated lab only. Own router only. Synthetic passphrases only. Never show real passwords or cookie values.

## A. Presentation talk track (~20:45 + Q&A)

Timing split: Zain 6:30 (slides 1–5, 17) + Q&A; Ilyas 8:00 (slides 6–11); Hassan 6:15 (slides 12–16). Total spoken time 20:45.

| Slide | Title | Speaker | Time | Say this (simple English) |
|---|---|---|---|---|
| 1 | Title | Zain | 0:45 | Assalam-o-Alaikum. We are Group 06: I am Zain, with Muhammad Ilyas and Muhammad Hassan. Our project is Wi-Fi Security Assessment and WPA2 Security Analysis for CS 353, under Mr. Ubaid Ullah. |
| 2 | Agenda — Who Presents What | Zain | 0:45 | I will open with the problem. Ilyas will explain our lab, method and evidence. Hassan will cover passphrases, secure settings and the demo. I will close with conclusions. Please keep questions for the end. |
| 3 | Introduction & Motivation | Zain | 1:15 | Wi-Fi is convenient, but one weak access point can expose every connected device. WPA2 encryption is only one part of security; passphrase strength, management access and updates also matter. Our goal was practical: assess one lab access point, understand WPA2, and give clear fixes. |
| 4 | The Security Problem | Zain | 1:15 | The problem is usually not one broken cipher. It is a combination: weak passphrase, risky features, unencrypted administration and no monitoring. Our project checks these layers together instead of only asking whether WPA2 is switched on. |
| 5 | Threat Model | Zain | 1:15 | Our assumed attacker is nearby, within radio range, but has no physical access and no valid password. They may try guessing, a fake access point, or weak administration. We did not test any network we do not own. That scope boundary is essential. |
| 6 | Lab Topology, Scope & Authorisation | Ilyas | 1:15 | This is our lab. The Huawei K562e-10 is the access point. We checked connectivity from Windows 11 and an Ubuntu VirtualBox machine, and analysed traffic with TShark and Wireshark. Everything was on our own authorised lab setup. |
| 7 | Methodology | Ilyas | 1:15 | Our method had six steps: record configuration, verify connectivity, summarise traffic, inspect DNS and HTTP, compare against a checklist, then report. Where evidence was missing, especially the WPA2 handshake capture, we say so clearly. |
| 8 | AP Configuration Findings | Ilyas | 1:15 | Both bands use WPA2-PSK. The 2.4 GHz band uses 20 MHz width; 5 GHz uses channel 153 (Auto) and 80 MHz. MAC filtering is off, but MAC addresses can be spoofed, so a strong passphrase and safe administration matter more. |
| 9 | Connectivity & Traffic Analysis | Ilyas | 1:15 | Connectivity was healthy: ping to 8.8.8.8 received four of four replies with zero percent loss. TShark showed Ethernet, IPv4 and IPv6, TCP and UDP, plus DNS, TLS, QUIC and ARP. DNS statistics remind us that name lookups can reveal activity if not encrypted. |
| 10 | Key Finding: HTTP Management Interface | Ilyas | 1:30 | Our key finding was readable HTTP GET and 200 OK, with session-cookie data, in Follow HTTP Stream of the router management interface. We never show the real cookie value. This is application-layer HTTP, not proof that WPA2 radio encryption was broken. The fix is HTTPS administration and restricted admin access. |
| 11 | WPA2 Four-Way Handshake | Ilyas | 1:30 | The passphrase itself is not sent. Both sides derive the PMK using PBKDF2 with the passphrase, SSID and 4096 iterations. Message 1 sends ANonce, message 2 sends SNonce and MIC, message 3 delivers the GTK, and message 4 confirms. This is explanation; we did not capture a real handshake. |
| 12 | Weak vs Strong Passphrases (Synthetic) | Hassan | 1:15 | These are synthetic examples, never real passwords. Eight digits are very weak. A dictionary word plus year is predictable. A long multi-word phrase is strong and memorable. Entropy numbers are estimates; predictability matters as much as length. |
| 13 | Secure AP Configuration Checklist | Hassan | 1:15 | Prefer WPA3, otherwise WPA2-AES with a long passphrase. Disable WPS, change default admin credentials, use HTTPS administration, update firmware, review devices, and use guest isolation. MAC filtering and hidden SSID are weak controls. |
| 14 | Live Demo: Assessment Dashboard | Hassan | 1:15 | Our local dashboard supports the demo: assess our own router IP, work through the checklist, compare synthetic passphrases, run the clearly labelled handshake simulator, and import Wireshark CSV data. It is an assessment aid, not a hacking tool. |
| 15 | Testing & Evaluation Summary | Hassan | 1:15 | Configuration was recorded, connectivity verified, traffic profiled, and the HTTP management risk identified. Our evaluation is honest about scope: a configuration and traffic assessment, not a full penetration test. |
| 16 | Limitations & Future Work | Hassan | 1:15 | No monitor-mode capture was performed, so no real WPA2 handshake was captured and no cracking was attempted. The next lab step is authorised monitor mode on our own AP, reconnect a lab client, and filter eapol in Wireshark. |
| 17 | Conclusion & Recommendations | Zain | 1:15 | WPA2-PSK on both bands is a good baseline, but the management interface needs HTTPS and strong credentials. Use a long unique passphrase, disable WPS, update firmware and review devices. Wi-Fi security is encryption plus configuration plus monitoring. |
| 18 | Thank You / Q&A | Zain | Q&A | Thank you for listening. We welcome your questions. Ilyas can answer lab and traffic questions, Hassan passphrase and demo questions, and I will answer scope and conclusion questions. |

## B. Demo video storyboard (7:00, within 5–8 minutes)

| Time | Screen action | Narration line |
|---|---|---|
| 0:00–0:40 | Title screen: project, Group 06, course. No passwords visible. | Assalam-o-Alaikum, we are Group 06. This is our Wi-Fi security assessment of our own authorised lab router. |
| 0:40–1:40 | Open dashboard; enter own lab router IP only; run assessment. | We assess only our own lab router IP. We never scan or test anyone else's network. |
| 1:40–2:40 | Walk through secure-configuration checklist; tick WPA2, WPS, admin, firmware items. | This checklist turns our findings into actions: strong passphrase, WPS off, HTTPS admin, updated firmware. |
| 2:40–3:40 | Passphrase comparator with synthetic examples only (weak vs long phrase). | These are synthetic examples. Length and unpredictability make guessing much harder. |
| 3:40–4:40 | Handshake simulator; point to 'simulation' label; step messages 1–4. | This is a simulation, not a captured handshake. It shows ANonce, SNonce, MIC and GTK. |
| 4:40–5:50 | Wireshark: apply dns filter, then http filter; show Follow HTTP Stream concept with cookie/password hidden or blurred. | DNS and HTTP can be readable. We hide all cookie values and passwords. HTTPS would encrypt this. |
| 5:50–6:40 | Return to dashboard summary / recommendations slide. | Our main fixes are HTTPS administration, a long unique passphrase, WPS off, and regular firmware updates. |
| 6:40–7:00 | Closing title with group names. | Thank you. This was Group 06, CS 353 Information Security. |

Safety reminders: own lab only; hide/blur passwords and cookie values; synthetic passphrases only; label the handshake simulator as a simulation; do not claim a captured handshake.

## C. Live demo run-order checklist (presentation day)

- [ ] Before class: charge laptop; copy PPTX, PDF backup, dashboard and demo video to laptop + USB.
- [ ] Open the PDF once to confirm fonts and slide order; keep it ready as fallback.
- [ ] Start dashboard locally and test it with the lab router IP before the presentation begins.
- [ ] Prepare synthetic passphrases only; close any window showing real passwords or cookie values.
- [ ] Run order: Zain (slides 1–5) → Ilyas (6–11) → Hassan (12–16, incl. demo on slide 14) → Zain (17–18).
- [ ] Demo order: dashboard assessment → checklist → passphrase comparator → handshake simulator (say 'simulation') → Wireshark DNS/HTTP filters → recommendations.
- [ ] If the router is unreachable: do not debug live for more than ~1 minute; switch to screenshots/PDF and explain the recorded evidence.
- [ ] If the dashboard fails: use the PDF slides and demo video; narrate the same steps from the storyboard.
- [ ] If Wireshark fails: show the recorded protocol hierarchy / DNS findings on slide 9 and describe the dns and http filters verbally.
- [ ] Never show real cookie values, admin passwords or the real Wi-Fi passphrase on screen or in the video.
- [ ] Optional supplement only: a friend's Cisco topology was mentioned but not supplied — do not present it unless it is provided and verified before class.

## D. Likely viva questions and model answers (~30 seconds each)

**Q1. What is the difference between WPA2 and WPA3?**

WPA2-PSK uses a shared passphrase and the four-way handshake. WPA3 uses SAE, which gives stronger protection against offline guessing and forward secrecy. WPA3 is preferred where devices support it.

**Q2. Explain the WPA2 four-way handshake.**

Message 1: AP sends ANonce. Message 2: client sends SNonce and MIC. Message 3: AP sends GTK with MIC. Message 4: client confirms. Both sides prove they know the PMK without sending the passphrase.

**Q3. What are PMK and PTK?**

PMK is the pairwise master key derived from passphrase and SSID. PTK is the session key derived from PMK, nonces and MAC addresses; it encrypts unicast traffic for that session.

**Q4. Why does passphrase length matter?**

Each extra unpredictable character multiplies the guessing space. A long phrase makes brute-force and dictionary attacks take far longer, even if a handshake were captured.

**Q5. What is PBKDF2 with 4096 iterations?**

PBKDF2 repeatedly hashes passphrase plus SSID 4096 times to derive the PMK. The repetition slows guessing, but 4096 is modest today, so passphrase strength still matters.

**Q6. Why is WPS risky?**

WPS PIN mode has a design weakness that can allow PIN guessing in parts. It adds an attack path, so we recommend disabling WPS.

**Q7. Why is MAC filtering weak?**

MAC addresses are sent in the clear and can be spoofed by copying an allowed address. It is not authentication and not a substitute for WPA2/WPA3.

**Q8. HTTP vs HTTPS for router administration?**

HTTP is readable, so session cookies can be seen on the local network, as in our finding. HTTPS encrypts the admin session and protects credentials and cookies.

**Q9. What can DNS visibility reveal?**

Unencrypted DNS shows which domains a device looks up, revealing activity patterns even when page content uses TLS. Encrypted DNS (DoH/DoT) reduces this.

**Q10. What did the TShark hierarchy show?**

Ethernet with IPv4/IPv6, TCP and UDP, plus DNS, TLS, QUIC and ARP — a normal traffic mix. It profiled protocols; it did not by itself prove any attack.

**Q11. Why was no WPA2 handshake captured?**

Honest answer: we did not perform a monitor-mode capture in this run, and no cracking was attempted. Next lab step: authorised monitor mode on our own AP, reconnect a lab client, filter eapol in Wireshark, and verify messages 1–4.

**Q12. What is an evil twin attack?**

An attacker creates a fake AP with the same SSID to trick clients into connecting, then may intercept traffic or harvest credentials. Strong passphrase, WPA3 and user awareness help.

**Q13. Why use guest network / client isolation?**

Guests and IoT devices are separated from trusted devices, so one compromised device cannot easily reach laptops or the admin interface.

**Q14. Why update router firmware?**

Firmware updates patch known vulnerabilities in the AP software. An unpatched router can be compromised even with a strong Wi-Fi passphrase.

**Q15. What was your scope and authorisation?**

Only our own authorised lab router and devices, synthetic passphrases, no external penetration test and no testing of other people's networks. That keeps the work legal and ethical.

