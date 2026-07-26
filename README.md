# 🛡️ Linux Log Deخfender: Automated SSH Mitigation Engine

A lightweight, high-performance Python security tool designed for **SOC Automation** and **Host-Based Intrusion Prevention (HIPS)**. It parses Linux authentication logs (`/var/log/auth.log`), detects SSH Brute-Force patterns using Regular Expressions, and dynamically enforces Layer 3/4 packet filtering via the Linux Kernel Netfilter (`iptables`).

---

## 📐 Architecture & Incident Response Workflow

```text
  [ Attacker / Botnet ] ───► (Failed SSH Login Attempts)
                                        │
                                        ▼
┌────────────────────────────────────────────────────────────────────────┐
│ 1. Log Ingestion & Event Monitoring                                    │
│    Target: /var/log/auth.log (Syslog Data Stream)                      │
└───────────────────────────────────┬────────────────────────────────────┘
                                    │
                                    ▼
┌────────────────────────────────────────────────────────────────────────┐
│ 2. Threat Detection Engine (Python Script)                             │
│    - Regex Pattern Matching: Isolates Source IP Addresses              │
│    - Frequency Analysis: Aggregates failures via Counter               │
│    - Threshold Evaluation: Flags IPs exceeding MAX_ATTEMPTS (e.g., 3)   │
└───────────────────────────────────┬────────────────────────────────────┘
                                    │ (Threshold Exceeded)
                                    ▼
┌────────────────────────────────────────────────────────────────────────┐
│ 3. Automated Containment & Mitigation (Linux Netfilter)                │
│    - Command Generation: `sudo iptables -A INPUT -s <IP> -j DROP`      │
│    - Kernel-Level Enforcement: Blocks TCP traffic at Layer 3/Layer 4   │
└────────────────────────────────────────────────────────────────────────┘
💡 Key Features & Security Concepts
Automated Log Parsing: Efficient extraction of malicious IP addresses from raw syslogs using Python's re (Regular Expressions) module.

Rate Limiting & Thresholding: Eliminates false positives (e.g., accidental password typos) by aggregating failed attempt frequencies.

Active Incident Response: Seamlessly interfaces with the Linux Kernel firewall via Python subprocess for dynamic threat containment.

Host-Based Defense (CCNA + Linux Alignment): Enforces packet drop rules directly at the OS level before application resources are exhausted.

📸 Execution Proof
CLI Output Trace
Plaintext
➜  linux-log-defender python3 defender.py
[*] Analyzing Authentication Logs for Brute-Force activity...

[!] IP Address: 192.168.1.105 | Failed Attempts: 3
[🚨 ALERT] Threshold exceeded for 192.168.1.105! Triggering Netfilter Firewall...
[+] Executing: sudo iptables -A INPUT -s 192.168.1.105 -j DROP
[✔] Successfully blocked 192.168.1.105 at Layer 3/4 Firewall level.

[!] IP Address: 10.0.0.5 | Failed Attempts: 1
🛠️ Tech Stack
Language: Python 3.x

Core Modules: re, subprocess, collections

Target OS: Linux (Ubuntu, Debian, WSL2, Kali)

Firewall Subsystem: Netfilter (iptables)

🚀 Installation & Quick Start
Prerequisites
Ensure your Linux system has python3 and iptables installed:

Bash
sudo apt update && sudo apt install python3 iptables -y
Execution Steps
Clone the repository:

Bash
git clone [https://github.com/Ma7-png/Linux-log-defender.git](https://github.com/Ma7-png/Linux-log-defender.git)
cd Linux-log-defender
Run the security engine with administrative privileges:

Bash
sudo python3 defender.py
🛣️ Future Roadmap
[ ] Add live log tailing using file pointers for continuous real-time monitoring.

[ ] Implement an automated unban timer (Expiring Firewall Rules).

[ ] Integrate Webhook alerts for Discord/Telegram SOC channels.

👤 Author
Mahmoud Gamal - Cybersecurity & Networking Student

GitHub: @Ma7-png
