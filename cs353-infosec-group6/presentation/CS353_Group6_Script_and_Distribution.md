# CS353 Group 6 — Presentation Script and Distribution of Work

**Project:** Wi-Fi Security Assessment and WPA2 Security Analysis
**Course:** CS353 Information Security — NUST Balochistan Campus — Fall 2026
**Group 6:** Muhammad Hassan (Group Leader) and Muhammad Ilyas
**Instructor:** Mr. Ubaid Ullah | **Lab Engineer:** Engr. Muhammad Abid Hussain
**Format:** 18 slides (specification: minimum 15 slides), about 20 minutes 55 seconds of speaking, then Q&A. Demo video: 5–8 minutes.
**Repository:** github.com/m-hassan-ai/cs353-infosec-group6 (public; only the 4 root files are uploaded so far — the project folders and the v1.0 release are still missing. See Section 8. Do not claim this is done.)

> **Safety rule for the whole presentation:** Authorised lab only. We test only our own router and our own devices. We never show the real Wi-Fi password, the real admin password, or any real session-cookie value on screen. All passphrase examples are synthetic.

---

## 1. Who Does What

| Area | Muhammad Hassan (Group Leader) | Muhammad Ilyas |
|---|---|---|
| Slides | 1, 2, 6, 7, 8, 9, 10, 11, 13, 14, second half of 16, 18 | 3, 4, 5, 12, 15, first half of 16, 17 |
| Speaking time | About 10 minutes 55 seconds | About 10 minutes 00 seconds |
| Main topics | Opening, problem and objectives, WPA2 and handshake theory, router configuration, live frontend demo, Wireshark live traffic, HTTP finding, passphrase comparison, part of recommendations, conclusion and Q&A lead | Scope and threat model, topology (Cisco + lab diagram, devices, IP/gateway, Windows/Ubuntu), network fundamentals (IP, subnet, gateway, DNS, DHCP), connectivity testing, TShark protocol hierarchy and DNS statistics, secure AP checklist, limitations and future work |
| Live demo duty | Drives the laptop: router admin page, frontend dashboard, Wireshark capture and filters | Stands ready with the fallback screenshots/PDF, watches the clock, gives Hassan a quiet time signal at 18 minutes |
| Viva duty | WPA2/WPA3, handshake, PMK/PTK, passphrase, HTTP vs HTTPS, dashboard/frontend questions | Topology, IP/subnet/gateway/DNS/DHCP, connectivity, TShark/DNS statistics, checklist, limitations questions |
| Preparation duty | Start backend, test dashboard and Wireshark before class, keep passwords hidden | Bring/prepare the Cisco topology file and screenshot, practise topology and fundamentals lines, keep PDF backup ready |

**Total speaking time: 20 minutes 55 seconds** (Hassan about 10:55, Ilyas about 10:00), plus Q&A. This fits the 20-minute specification; if the class is running late, use the short cuts marked in the run-of-show.

---

## 2. Slide-by-Slide Exact Spoken Script

Learn these lines as they are written. Speak slowly. One idea per sentence. The **Handover** line is spoken by the person who is finishing, so the change of speaker sounds smooth.

### Slide 1 — Title (Hassan, 0:40)

**Say:** "Assalam-o-Alaikum, respected teacher and dear class. I am Muhammad Hassan, the group leader of Group 6, and with me is Muhammad Ilyas. Our project is Wi-Fi Security Assessment and WPA2 Security Analysis, for CS353 Information Security, under Mr. Ubaid Ullah, with Engr. Muhammad Abid Hussain as our lab engineer. In this presentation we will show how we assessed our own lab router, what we found, and how to fix it."

**Handover:** "Let me start with the problem we wanted to solve."

### Slide 2 — Problem and Objectives (Hassan, 1:00)

**Say:** "Wi-Fi is in every home, hostel and office. But one weak access point can expose every connected device. Many people think, if WPA2 is on, we are fully safe. That is not true. Security also depends on the passphrase, on the router admin page, on features like WPS, and on firmware updates. So our objectives were four. First, check the real configuration of our lab router. Second, understand WPA2 and its four-way handshake properly. Third, observe real traffic with TShark and Wireshark. And fourth, give a clear, practical checklist to make a home Wi-Fi safer. Everything was done only on our own authorised lab setup."

**Handover:** "Now Ilyas will explain our scope and the attacker we assumed."

### Slide 3 — Scope and Threat Model (Ilyas, 1:15)

**Say:** "Thank you, Hassan. Our scope was small and clear. We assessed one lab router, the Huawei K562e-10, and our own devices only. We did not test any network that we do not own. Our threat model is this. The attacker is nearby, inside Wi-Fi range, for example in the next room or outside the building. The attacker has no physical access to the router and does not know the password. Such an attacker can listen to radio traffic, try to guess a weak passphrase, create a fake access point with the same name, or attack a weak admin page. Our job was to check how well our setup resists this attacker. This is an assessment, not a full penetration test, and we will be honest about what we did not capture."

**Handover:** "Next, I will show the topology of our lab."

### Slide 4 — Topology: Cisco Design and Lab Setup (Ilyas, 1:45)

**Say:** "This slide has two parts. On one side is the Cisco topology design. It shows the idea of a small network: the router is the centre, it connects the local devices on the LAN side, and it connects to the internet on the WAN side. Every device gets its own IP address, and all devices use the router as their gateway to go outside. On the other side is our real lab. The Huawei K562e-10 is the access point. It gives two bands, 2.4 gigahertz and 5 gigahertz. Our laptop connected on Wi-Fi. We checked the network from Windows with ipconfig, and from Ubuntu with the ip and route commands. The router is the gateway, so traffic from the laptop first goes to the router, and then to the internet. For traffic analysis we used TShark and Wireshark on our own machine. Please note, the Cisco part is a design diagram to explain the structure, and the Huawei router is the real device we assessed. Both follow the same idea: devices, access point, gateway, internet."

**Handover:** "Now let me explain the basic network values and our connectivity test."

### Slide 5 — IP, Connectivity and Network Fundamentals (Ilyas, 1:45)

**Say:** "First, four basic ideas. An IP address is the identity of a device on the network. The subnet tells which addresses are local, in the same network. The gateway is the router address; if a packet is going outside the local network, it goes to the gateway first. DHCP is the service that automatically gives IP addresses to devices, so we do not set them by hand. And DNS converts names, like a website name, into IP addresses. In our test, Windows ipconfig and Ubuntu ip and route commands confirmed the laptop had a local IP address and the router as its default gateway. Then we tested connectivity with ping to 8.8.8.8. We sent four packets, we received four replies, and packet loss was zero percent. So the connection was healthy. This test is important, because before we talk about security, we must confirm the network is working normally. A healthy network can still have security weaknesses, and that is what Hassan will show next in WPA2."

**Handover:** "Hassan, please explain WPA2 for us."

### Slide 6 — WPA2 Basics (Hassan, 1:00)

**Say:** "Thank you, Ilyas. WPA2 is the security standard that protects Wi-Fi traffic between the device and the access point. In WPA2-PSK, PSK means pre-shared key. All devices use the same passphrase. But the passphrase itself is never sent in the air. Instead, both sides derive keys from it and prove they know it. WPA2 uses AES encryption, which is strong. So normally, the weak point is not AES. The weak point is a short or predictable passphrase, or a weak router configuration. That is why our project checks configuration and passphrase together with encryption."

**Handover:** "Now the most important theory part: the four-way handshake."

### Slide 7 — WPA2 Four-Way Handshake (Hassan, 1:15)

**Say:** "When a device joins, a four-way handshake happens. First, both sides derive the PMK, the pairwise master key, from the passphrase and the SSID, using PBKDF2 with 4096 iterations. Then message one: the access point sends a random number, ANonce. Message two: the client sends its random number, SNonce, and a MIC, which is a proof that it knows the PMK. From the PMK and these nonces, both sides derive the PTK, the session key for this device. Message three: the access point sends the GTK, the group key for broadcast traffic, protected by the PTK. Message four: the client confirms, and secure communication starts. Please note honestly: we explain and simulate this handshake. We did not capture a real handshake in this run, because that needs monitor mode. We will explain that limitation later."

**Handover:** "Now let us see the real configuration of our router."

### Slide 8 — Router Configuration Findings (Hassan, 1:00, then live cue)

**Say:** "Our Huawei K562e-10 uses WPA2-PSK on both bands. That is a good baseline. The 2.4 gigahertz band uses 802.11 b, g, n and ax, with automatic channel and 20 megahertz width. The 5 gigahertz band uses a, n, ac and ax, on channel 153 automatic, with 80 megahertz width. So 5 gigahertz is faster, and 2.4 gigahertz has longer range. MAC filtering was off. We will explain later why MAC filtering is only a weak control. The main question is not only which encryption is on, but also how the router is managed. Let me show you the admin page live."

**Live cue:** Go to the router admin page now (see run-of-show, Section 3). Show WPA2-PSK on both bands. Never open or show the password field.

**Handover after the live look:** "Now I will show our live demo roadmap."

### Slide 9 — Live Demo Roadmap (Hassan, 0:30)

**Say:** "Our live demo has three parts. First, our own frontend dashboard, which assesses our own router. Second, Wireshark, where we capture our own traffic and apply filters. Third, we connect the live results back to our findings: DNS, HTTP, and the handshake. Ilyas will then explain the protocol statistics. Please keep questions for the end, so the demo stays smooth."

**Handover:** "Let us open the dashboard."

### Slide 10 — Live Frontend Dashboard (Hassan, 1:15, live)

**Say while doing it:** "This is our assessment dashboard, running locally on my laptop at 127.0.0.1 port 8000. I enter only our own gateway IP address. I tick the authorisation box, because this tool must only be used on a network we own. Then I run the assessment. The backend checks which common ports answer, for example 80 and 443 for web, and it reads the HTTP headers and the TLS certificate if present. It also refuses public IP addresses, so it cannot be used against someone else's network. Please note, this is an assessment aid, not a hacking tool. It does not guess passwords, and it does not capture anyone's traffic."

**Handover:** "Now let us look at real traffic in Wireshark."

### Slide 11 — Wireshark Live Traffic (Hassan, 1:15, live)

**Say while doing it:** "I start the capture on the Wi-Fi interface. Now I generate normal traffic: I open a website, I ping the gateway, and I run nslookup. Now I stop the capture. With the dns filter, we see name lookups. With tls, we see encrypted web traffic; we can see it exists, but we cannot read the content. With arp, we see local address mapping. With http, we would see readable web traffic, and that connects to our key finding. With eapol, we would look for handshake frames, but honestly, in normal managed mode we do not see other devices' handshakes; that needs monitor mode. So this live capture shows our own traffic only."

**Handover:** "Ilyas will now explain the full protocol statistics from our recorded capture."

### Slide 12 — TShark Protocol Hierarchy and DNS Statistics (Ilyas, 1:45)

**Say:** "Thank you, Hassan. In our recorded analysis, we used TShark to make a protocol hierarchy. It showed Ethernet at the bottom, then IPv4 and IPv6, then TCP and UDP. Above that we saw DNS, TLS, QUIC and ARP. This is a normal traffic mix for a working network. TCP is used when delivery must be reliable, for example web pages. UDP is used when speed is more important, for example DNS lookups and QUIC. TLS means the web content is encrypted. QUIC is the newer encrypted transport used by many websites. ARP maps IP addresses to MAC addresses inside the local network. The DNS statistics are very important for security. Even when a website uses HTTPS, a normal DNS lookup can show which domain the device asked for. So an observer may learn activity patterns, like which services are used, even without reading the page. That is why encrypted DNS, like DNS over HTTPS, is a good improvement. This hierarchy does not prove an attack. It profiles the traffic, and it tells us where privacy risks can exist."

**Handover:** "Now Hassan will show our key finding."

### Slide 13 — Key Finding: Readable HTTP Management Stream (Hassan, 1:00)

**Say:** "Our key finding is this. The router management interface was readable over HTTP. In Wireshark, using Follow HTTP Stream on our own router only, we could see readable HTTP requests, 200 OK responses, and session-cookie data. We have redacted the cookie value, and we never show it. Please understand this correctly: this is an application-layer problem. It does not mean WPA2 radio encryption was broken. It means the admin session itself was not encrypted, so someone on the local network could read session data. The fix is HTTPS administration, a strong unique admin password, and restricting who can reach the admin page."

**Handover:** "Next, why passphrase choice matters so much."

### Slide 14 — Passphrase Comparison, Synthetic Examples (Hassan, 0:50)

**Say:** "These examples are synthetic. They are not real passwords. An eight-digit number is very weak, because the guessing space is small. A dictionary word with a year is also predictable. A long phrase with several unrelated words is strong and still easy to remember. Every extra unpredictable character multiplies the guessing space. Remember, PBKDF2 with 4096 iterations slows guessing, but it cannot save a weak passphrase. Length and unpredictability together give real strength."

**Handover:** "Ilyas will now give the secure configuration checklist."

### Slide 15 — Secure AP Checklist (Ilyas, 1:30)

**Say:** "Thank you, Hassan. This is our secure access point checklist, in priority order. One, use WPA3 if all devices support it; otherwise WPA2 with AES and a long passphrase. Two, disable WPS, because its PIN mode has a known design weakness. Three, change the default admin username and password, and use HTTPS for administration. Four, update the router firmware regularly, because updates patch known vulnerabilities. Five, use a guest network for visitors and smart devices, so they are separated from your laptop. Six, review connected devices regularly and remove unknown devices. Seven, keep remote management from the internet off, unless it is really needed. MAC filtering and hiding the SSID are weak controls; they can be bypassed, so never depend on them alone. If a family follows only three items, they should be: long passphrase, WPS off, and firmware updated."

**Handover:** "Now our combined recommendations."

### Slide 16 — Recommendations (Ilyas 0:45, then Hassan 0:30)

**Ilyas says:** "Our recommendations follow directly from the evidence. Keep WPA2-PSK on both bands for now, and move to WPA3 when devices allow. Separate guests and IoT devices on a guest network. Turn on encrypted DNS where possible, so domain lookups are private. And review the connected-device list every month. These are low-cost steps with high benefit."

**Handover:** "Hassan, the management side, please."

**Hassan says:** "On the management side, enable HTTPS administration, set a strong unique admin password, disable WPS, and update firmware. Also, never manage the router from an untrusted network. Encryption, configuration and monitoring must work together."

**Handover:** "Ilyas will explain our limitations honestly."

### Slide 17 — Limitations and Future Work (Ilyas, 1:15)

**Say:** "We must be honest about limitations. First, we did not capture a real WPA2 four-way handshake, because that requires a monitor-mode adapter and a controlled reconnection in the lab. Our handshake part is explanation and simulation, clearly labelled. Second, we assessed one router model, so results may differ on other routers. Third, this was a configuration and traffic assessment, not a full penetration test, and no password cracking was attempted. For future work, the next lab step is authorised monitor mode on our own access point, reconnect our own lab client, filter eapol in Wireshark, and verify messages one to four. After that, we can compare WPA2 with WPA3 SAE on the same setup. Honest limitations make our conclusions trustworthy."

**Handover:** "Hassan will conclude our presentation."

### Slide 18 — Conclusion and Q&A (Hassan, 0:40, then Q&A)

**Say:** "To conclude: WPA2-PSK on both bands is a good baseline, but it is not the whole story. Our readable HTTP management stream shows why HTTPS administration matters. A long unique passphrase, WPS off, updated firmware, guest isolation and encrypted DNS make the network much safer. Wi-Fi security is encryption plus configuration plus monitoring. Thank you for listening. We welcome your questions. I will answer WPA2, demo and dashboard questions, and Ilyas will answer topology, network fundamentals and traffic-statistics questions."

**Timing check:** Hassan 0:40 + 1:00 + 1:00 + 1:15 + 1:00 + 0:30 + 1:15 + 1:15 + 1:00 + 0:50 + 0:30 + 0:40 = **10:55**. Ilyas 1:15 + 1:45 + 1:45 + 1:45 + 1:30 + 0:45 + 1:15 = **10:00**. **Total 20:55 + Q&A.**

---

## 3. Run-of-Show: Exact Cues on Presentation Day

### 3.1 Before class setup checklist (arrive 20 minutes early)

- [ ] Laptop charged, charger in bag, notifications off, sleep/screen-lock disabled for the presentation.
- [ ] USB backup ready: presentation PPTX, PDF backup, dashboard folder, demo video, screenshots folder.
- [ ] Router: bring the Huawei K562e-10 if the class setup allows it, with its power adapter. Power it on early and confirm both bands (2.4 GHz and 5 GHz) are broadcasting WPA2-PSK.
- [ ] Connect the presentation laptop to the lab router Wi-Fi. Confirm internet works (open one website). Note the gateway IP address from ipconfig before class.
- [ ] Hotspot fallback: keep a phone hotspot ready with data, but remember — the dashboard and Wireshark demo must target only our own lab router/gateway. The hotspot is only for internet access if the lab link fails, never as a target to assess.
- [ ] Start the backend before class: open the dashboard folder and run **run_demo.bat**. Confirm the dashboard opens at **127.0.0.1:8000** in the browser. Leave it running.
- [ ] Open browser tabs in this exact order: Tab 1 = presentation (or PDF), Tab 2 = router admin page (already logged in, parked on a safe status page, password fields never opened), Tab 3 = dashboard at 127.0.0.1:8000, Tab 4 = one normal website for generating traffic. Close every other tab and window, especially anything showing passwords or cookies.
- [ ] Open Wireshark. Select the **Wi-Fi interface** (the wireless adapter, not Ethernet, not loopback). Do a 10-second test capture, confirm packets appear, then stop and clear it. Leave Wireshark open and ready.
- [ ] Open a terminal ready for ping and nslookup commands.
- [ ] Projector: connect, set display to duplicate/mirror, check text is readable from the back row, check slide 1 and the dashboard both fit the screen. Set browser zoom so the dashboard is readable.
- [ ] Ilyas holds the PDF backup/screenshots ready and watches the clock. Agree the quiet signal: at 18 minutes, Ilyas shows two fingers, meaning wrap up in about two minutes.

### 3.2 Exact live cues during the talk

1. **After Slide 8 (router configuration):** Hassan says, "Let me show you the admin page live," and switches to Tab 2, the router admin page. Show the wireless settings page: point to **WPA2-PSK on the 2.4 GHz band** and **WPA2-PSK on the 5 GHz band**, and the channel/width values if visible. **Never click into, reveal, or show the Wi-Fi password or admin password.** If a password field is visible as dots, do not hover or click the eye icon. Speak for about 20–30 seconds, then return to the slides for Slide 9.
2. **After Slide 9 / on Slide 10 (frontend):** Hassan switches to Tab 3, the dashboard at **127.0.0.1:8000**. Enter the **gateway IP** (our own router only), tick the **authorisation** checkbox, and click Run. While it runs, speak the Slide 10 lines. Point to the port results and headers/certificate result. If it takes more than about 20 seconds, keep talking about why private-IP validation exists (Section 5) instead of waiting in silence.
3. **Slide 11 (Wireshark sequence), in this exact order:**
   - Switch to Wireshark. Confirm the **Wi-Fi interface** is selected. Click **Start capture**.
   - Generate traffic: open/refresh the website in Tab 4, run **ping** to the gateway in the terminal, run **nslookup** for a normal domain.
   - Click **Stop capture**.
   - Apply filters one by one and explain each in one or two sentences:
     - **dns** — name lookups: the device asks, "What is the IP address of this name?" Relation to project: unencrypted DNS can reveal which services a device uses, even when the website itself uses HTTPS. This is why DNS statistics mattered in our analysis.
     - **tls** — encrypted web traffic. Relation: content is protected; an observer sees that a connection exists, not the page content. This is the good example to compare with HTTP.
     - **http** — readable web traffic. Relation: this connects directly to our key finding, the readable HTTP router management stream. If no HTTP appears in the live capture, say so and refer to the recorded, redacted evidence on Slide 13. Do not manufacture traffic to the admin page live if it would expose session data.
     - **arp** — local mapping of IP addresses to MAC addresses. Relation: ARP works inside the local network and shows how devices find each other before sending traffic to the gateway.
     - **eapol** — the filter for WPA2 handshake frames. Relation, honestly: EAPOL handshake frames need monitor mode to capture properly for a joining client. In normal managed mode we generally do not capture a full handshake, and we did not capture a real one in this project. Our handshake is explanation plus simulation.
   - Also name the transport difference if TCP/UDP packets are visible: **TCP** is reliable and ordered, used for web traffic; **UDP** is fast and connectionless, used for DNS and QUIC.
   - **Follow HTTP Stream:** only ever on our **own router's** traffic, only from the recorded/redacted evidence. Never follow streams of other people's traffic, and never display a real cookie value. On presentation day, prefer showing the redacted screenshot on Slide 13 instead of doing this live.
4. **After Slide 11:** return to slides. Ilyas takes Slide 12. Hassan closes Wireshark capture (already stopped) so no accidental capture keeps running.

### 3.3 Short cuts if time is short

- Skip the live router admin look and use the Slide 8 screenshot (saves about 30 seconds).
- In Wireshark, show only dns and tls filters live, and name http/arp/eapol verbally (saves about 40 seconds).
- Never cut the honesty lines: no real handshake captured, synthetic passphrases, own lab only.

---

## 4. Fallback Plan: If Something Fails

**Rule: never debug live for more than about 60 seconds.** Smile, say the fallback line, and continue. The marks are for understanding, not for live luck.

- **If the router is unreachable / admin page does not load:** Say, "The lab router is not responding right now, so I will use our recorded evidence." Show the Slide 8 configuration screenshot and continue. Do not retype passwords repeatedly on the projector.
- **If there is no internet:** The dashboard (127.0.0.1:8000) and Wireshark local capture still work without internet. Ping the gateway instead of 8.8.8.8, use nslookup only if DNS answers, otherwise explain DNS from the recorded statistics. Use the phone hotspot only to restore general internet, not as an assessment target.
- **If the dashboard/backend fails:** First check run_demo.bat is still running and refresh 127.0.0.1:8000 once. If it still fails, switch to the dashboard screenshots and the demo video, and narrate the same steps: enter gateway IP, tick authorisation, run, read ports/headers. Explain the frontend from Section 5.
- **If Wireshark fails or shows no packets:** Check once that the Wi-Fi interface is selected. If still nothing, show the recorded protocol hierarchy and DNS statistics (Slide 12) and describe the dns/http/tls/arp/eapol filters verbally. State clearly that the recorded capture is from our lab run.
- **If the projector fails:** Continue speaking from the laptop screen, keep the same order, and offer the PDF. Do not restart the whole talk.
- **If time is cut by the teacher:** Jump to Slide 13 (key finding), Slide 15 (checklist), Slide 17 (limitations, one line), Slide 18 (conclusion).

---

## 5. Frontend Explained for Viva (Dashboard)

- **What it is:** A local assessment dashboard. The user enters the IP address of their own router/gateway, ticks an authorisation confirmation, and runs a small set of safe checks. Results are shown in the browser.
- **Frontend:** HTML for structure, CSS for styling, and JavaScript for interaction (reading the input, sending the request to the backend, and displaying results). The page itself cannot do raw network checks, which is why a backend exists.
- **Backend:** Python, using only the standard library. The web server is **http.server**. No external packages are needed, so it runs easily in the lab with run_demo.bat and serves the dashboard at 127.0.0.1:8000.
- **Port checks:** The backend uses the **socket** module to try connecting to common ports on the entered private IP: **80** (HTTP), **443** (HTTPS), **53** (DNS), **22** (SSH) and **23** (Telnet). An open port means a service answered; for example, open 23/Telnet would be a warning because Telnet is unencrypted, and open 80 with no 443 supports our HTTP-management concern.
- **HTTP headers:** The backend uses **urllib** to request the router's web page and read the response headers, for example the Server header. This helps identify the management interface type without logging in.
- **TLS certificate:** The backend uses the **ssl** module to connect on port 443, if available, and read certificate details. If there is no TLS service, that itself is a finding for the admin interface.
- **Private-IP validation:** The backend uses the **ipaddress** module to check that the entered address is a private/local address. Public IP addresses are refused. This is a safety design: the tool is only for assessing your own lab router.
- **Why a backend is needed at all:** Browsers cannot open raw TCP sockets to arbitrary ports, and browser security rules such as CORS block reading responses from other origins. So JavaScript asks our own local Python backend, and the backend performs the socket, urllib and ssl checks and returns simple results to the page.
- **No credentials:** The dashboard never asks for, stores, or sends the Wi-Fi passphrase or admin password. It does not guess passwords, does not capture other people's traffic, and does not attack anything. It is an assessment aid for an authorised lab.
- **One-line viva answer:** "HTML, CSS and JavaScript make the interface; a Python standard-library backend with http.server does the socket port checks, urllib header reading and ssl certificate check, and ipaddress validation keeps it limited to private addresses only."

---

## 6. Viva Questions and Model Answers (25)

Short answers. Say the bold idea first, then one supporting sentence. Hassan answers Q1–Q13. Ilyas answers Q14–Q25.

### Hassan (Q1–Q13)

**Q1. How is the PMK derived?** The PMK is derived from the passphrase and the SSID using PBKDF2 with 4096 iterations. The passphrase itself is never sent over the air.

**Q2. What are PTK and GTK?** The PTK is the per-session key for one client, derived from the PMK, ANonce, SNonce and MAC addresses. The GTK is the group key used for broadcast and multicast traffic.

**Q3. Explain the four-way handshake in short.** Message 1 sends ANonce, message 2 sends SNonce and MIC, message 3 delivers the GTK with MIC, and message 4 confirms. Both sides prove they know the PMK without sending the passphrase.

**Q4. WPA2 vs WPA3?** WPA2-PSK uses a shared passphrase and the four-way handshake, and a captured handshake can be attacked offline. WPA3 uses SAE, which resists offline guessing better and gives forward secrecy.

**Q5. Why is WPS risky?** WPS PIN mode has a design weakness that allows the PIN to be guessed in parts. It adds an extra attack path, so we recommend disabling WPS.

**Q6. Why is MAC filtering weak?** MAC addresses are visible in Wi-Fi frames and can be spoofed by copying an allowed address. It is not real authentication and cannot replace WPA2 or WPA3.

**Q7. HTTP vs HTTPS for router administration?** HTTP is readable, so session cookies can be seen on the local network, as in our finding. HTTPS encrypts the admin session and protects credentials and cookies.

**Q8. Did you break WPA2 encryption?** No. Our key finding is application-layer HTTP management traffic. WPA2 radio encryption was not broken, and we make no such claim.

**Q9. Why does passphrase length matter?** Each extra unpredictable character multiplies the guessing space. PBKDF2 with 4096 iterations slows guessing, but a long unpredictable phrase is what makes guessing impractical.

**Q10. What does your dashboard check?** It checks common ports (80, 443, 53, 22, 23) with sockets, reads HTTP headers with urllib, and checks the TLS certificate with ssl, only for a private IP entered by the user.

**Q11. Why does the dashboard need a Python backend?** Browsers cannot open raw sockets and CORS blocks reading other origins. The local Python http.server backend does the network checks and returns results to the JavaScript frontend.

**Q12. Why private-IP validation?** The ipaddress check refuses public addresses, so the tool can only assess a local lab router. This keeps the project authorised and ethical by design.

**Q13. Why did you not capture a real handshake?** Honestly, a proper capture needs monitor mode and a controlled client reconnection, which we did not perform in this run. Our handshake is explanation and simulation, and the monitor-mode capture is our stated future lab step.

### Ilyas (Q14–Q25)

**Q14. Explain your topology.** The Huawei K562e-10 is the access point and gateway. The laptop connects by Wi-Fi on 2.4 or 5 GHz, and traffic to the internet goes through the router. The Cisco diagram shows the same LAN-to-WAN structure as a design.

**Q15. What is an IP address and a subnet?** An IP address identifies a device on the network. The subnet defines which addresses are local, so devices know whether to send directly or via the gateway.

**Q16. What is the gateway?** The gateway is the router's local IP address. Any packet going outside the local network is sent to the gateway first.

**Q17. What does DHCP do?** DHCP automatically assigns IP addresses and settings like gateway and DNS to devices when they join, so users do not configure them manually.

**Q18. What does DNS do, and what is the DNS risk?** DNS converts domain names into IP addresses. Unencrypted DNS lookups can reveal which services a device uses, even when the website content is protected by TLS.

**Q19. What did your connectivity test show?** Ping to 8.8.8.8 sent four packets, received four replies, with zero percent loss. Windows ipconfig and Ubuntu ip/route confirmed the local IP and gateway, so connectivity was healthy.

**Q20. What did the TShark hierarchy show?** Ethernet, IPv4 and IPv6, TCP and UDP, plus DNS, TLS, QUIC and ARP. It is a normal traffic profile; it does not by itself prove any attack.

**Q21. TCP vs UDP?** TCP is reliable and ordered, used for web traffic where every byte matters. UDP is fast and connectionless, used for DNS and QUIC where speed matters more.

**Q22. What is ARP for?** ARP maps an IP address to a MAC address inside the local network, so a device knows where to send frames locally, including to the gateway.

**Q23. What is on your secure AP checklist?** WPA3 if possible, otherwise WPA2-AES with a long passphrase; WPS off; strong admin password with HTTPS; firmware updates; guest network isolation; review connected devices; remote management off.

**Q24. Why guest network and firmware updates?** A guest network separates visitors and IoT devices from trusted laptops, limiting damage if one device is compromised. Firmware updates patch known router vulnerabilities that a strong passphrase cannot fix.

**Q25. What are your limitations and future work?** We assessed one router, captured no real handshake, and attempted no cracking; it was an assessment, not a full penetration test. Future work is authorised monitor-mode capture of our own AP with the eapol filter, then a WPA2 vs WPA3 SAE comparison.

---

## 7. Demo Video Storyboard (5–8 Minutes, Two Members)

Target length about **6 minutes 30 seconds**. Record the screen with voice-over. Hide/blur all passwords and cookie values. Synthetic passphrases only. Label the handshake as a simulation on screen and in speech.

| Time | Who | Screen action | Exact narration line |
|---|---|---|---|
| 0:00–0:35 | Hassan | Title screen: project, Group 6, CS353, both names. No passwords visible. | "Assalam-o-Alaikum. I am Muhammad Hassan, group leader of Group 6, with Muhammad Ilyas. This is our Wi-Fi security assessment of our own authorised lab router, for CS353 Information Security." |
| 0:35–1:15 | Ilyas | Show topology slide/diagram, then router bands. | "Our lab uses a Huawei K562e-10 with WPA2-PSK on both 2.4 and 5 gigahertz bands. The laptop connects by Wi-Fi, and the router is the gateway to the internet." |
| 1:15–2:15 | Hassan | Open dashboard at 127.0.0.1:8000, enter own gateway IP, tick authorisation, run assessment, show port/header results. | "This is our local dashboard. We enter only our own gateway IP, confirm authorisation, and run the assessment. It checks common ports and reads headers. It never asks for any password." |
| 2:15–3:05 | Ilyas | Show secure checklist; tick WPA2/WPA3, WPS off, HTTPS admin, firmware, guest network. | "This checklist turns findings into actions: long passphrase, WPS off, HTTPS administration, updated firmware, and a separate guest network." |
| 3:05–3:50 | Hassan | Passphrase comparison with synthetic examples only. | "These passphrases are synthetic examples. Eight digits are weak, a word plus year is predictable, and a long multi-word phrase is strong and memorable." |
| 3:50–4:40 | Hassan | Handshake simulator; point to the simulation label; step messages 1–4. | "This is a simulation, not a captured handshake. Message one sends ANonce, message two SNonce and MIC, message three delivers the GTK, and message four confirms." |
| 4:40–5:45 | Ilyas | Wireshark recorded capture: dns filter, then tls, then http concept with redacted screenshot; cookie/password hidden. | "In Wireshark, DNS lookups can reveal which services are used, TLS content is encrypted, but HTTP is readable. Our key finding was readable HTTP management traffic, with the cookie value redacted." |
| 5:45–6:15 | Ilyas | Recommendations/limitations slide. | "Our main fixes are HTTPS administration, a long unique passphrase, WPS off and firmware updates. Honestly, we captured no real handshake; monitor-mode capture is our future lab step." |
| 6:15–6:30 | Hassan | Closing title with both names. | "Thank you. This was Group 6: Muhammad Hassan and Muhammad Ilyas, CS353 Information Security." |

---

## 8. GitHub Upload Checklist (Not Done Yet — Do Not Claim Otherwise)

Current honest status: the repository **github.com/m-hassan-ai/cs353-infosec-group6** is public, but only the **4 root files** are uploaded. The project folders and the **v1.0** release are still missing. Complete these steps before saying the repository is finished:

- [ ] Prepare the final local project folder with these subfolders: **src, report, presentation, docs, tests, data, results, scripts, config**. Confirm no real passwords, cookie values, or private data are inside any file.
- [ ] Open github.com/m-hassan-ai/cs353-infosec-group6 and sign in.
- [ ] For each missing folder: click **Add file → Upload files**, drag the folder (or its files) in, write a clear commit message such as "Add src folder", and commit. Repeat until src, report, presentation, docs, tests, data, results, scripts and config are all visible in the repository. Large files: if an upload is rejected, split it or compress it and note it in the README.
- [ ] Open the repository root and verify the README renders correctly: correct project title, both member names (Muhammad Hassan, Group Leader, and Muhammad Ilyas), course CS353, instructor Mr. Ubaid Ullah, lab engineer Engr. Muhammad Abid Hussain, how to run the dashboard (run_demo.bat, 127.0.0.1:8000), authorised-lab-only warning, and honest limitation that no real handshake was captured.
- [ ] Check every README link/path actually exists in the uploaded folders. Fix any line that names a file the repository does not contain.
- [ ] Create the release: go to **Releases → Draft a new release**, tag **v1.0**, title "CS353 Group 6 Wi-Fi Security Assessment v1.0", short notes (report, presentation, dashboard, demo), attach the final package ZIP if available, then publish.
- [ ] Final verification: open the repository in a private/incognito window, confirm folders, README and v1.0 release are publicly visible, and only then report the repository as complete.
