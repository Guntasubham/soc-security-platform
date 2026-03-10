import time
import random

log_file = "logs/auth.log"

print("Simulating cyber attacks...\n")

# Public IPs so GeoIP map can locate them
attacker_ips = [
    "8.8.8.8",          # USA
    "1.1.1.1",          # Australia
    "185.220.101.45",   # Germany
    "45.33.32.156",     # USA
    "103.45.78.22"      # Asia
]

for i in range(15):

    ip = random.choice(attacker_ips)

    log = f"Mar 5 10:21:32 server sshd[1234]: Failed password for admin from {ip} port 22\n"

    with open(log_file, "a") as f:
        f.write(log)

    print(f"Attack attempt from {ip}")

    time.sleep(0.5)

print("\nAttack simulation complete.")