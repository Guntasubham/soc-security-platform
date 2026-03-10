import sys
import os
sys.path.append(os.path.abspath(os.path.dirname(__file__)))
from src.log_collector import monitor_log
from src.log_parser import parse_log
from src.brute_force_detector import detect_brute_force
from src.mitre_mapper import map_attack
from src.alert_engine import generate_alert

log_stream = monitor_log("logs/auth.log")

for line in log_stream:

    data = parse_log(line)

    ip = data["ip"]
    event = data["event"]

    if ip is None:
        continue

    if detect_brute_force(ip,event):

        attack = "brute_force"

        mitre = map_attack(attack)

        generate_alert(ip,attack,mitre)