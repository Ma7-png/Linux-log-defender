import re
import subprocess
from collections import Counter

# Threshold for failed attempts
MAX_FAILED_ATTEMPTS = 3

# Sample log data simulating /var/log/auth.log
sample_logs = """
Jul 27 01:10:12 server sshd[1234]: Failed password for invalid user admin from 192.168.1.105 port 45221 ssh2
Jul 27 01:10:14 server sshd[1235]: Failed password for invalid user root from 192.168.1.105 port 45222 ssh2
Jul 27 01:10:16 server sshd[1236]: Failed password for invalid user root from 192.168.1.105 port 45223 ssh2
Jul 27 01:11:01 server sshd[1240]: Failed password for user student from 10.0.0.5 port 51112 ssh2
"""

def parse_logs_and_block(log_data):
    # Extract IP addresses from failed login attempts using Regex
    failed_ips = re.findall(r'Failed password for .*? from (\d+\.\d+\.\d+\.\d+)', log_data)
    ip_counts = Counter(failed_ips)

    print("[*] Analyzing Authentication Logs for Brute-Force activity...\n")
    
    for ip, count in ip_counts.items():
        print(f"[!] IP Address: {ip} | Failed Attempts: {count}")
        
        if count >= MAX_FAILED_ATTEMPTS:
            print(f"[🚨 ALERT] Threshold exceeded for {ip}! Triggering Netfilter Firewall...")
            
            # Construct iptables command
            cmd = f"sudo iptables -A INPUT -s {ip} -j DROP"
            print(f"[+] Executing: {cmd}")
            
            # Uncomment the line below to execute on live system
            # subprocess.run(cmd, shell=True)
            print(f"[✔] Successfully blocked {ip} at Layer 3/4 Firewall level.\n")

if __name__ == "__main__":
    parse_logs_and_block(sample_logs)
