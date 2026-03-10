import subprocess
import sys
import threading
import webbrowser
import time

print("\nStarting SOC Security Platform...\n")

python_exec = sys.executable


def start_dashboard():
    subprocess.Popen([python_exec, "dashboard/app.py"])


def start_detection():
    subprocess.Popen([python_exec, "main.py"])


def simulate_attack():

    time.sleep(3)

    print("Generating sample attack logs...\n")

    log_file = "logs/auth.log"

    for i in range(10):

        log = "Mar 5 10:21:32 server sshd[1234]: Failed password for admin from 8.8.8.8 port 22\n"

        with open(log_file, "a") as f:
            f.write(log)

        time.sleep(0.5)


def open_browser():

    time.sleep(4)

    webbrowser.open("http://127.0.0.1:5000")


if __name__ == "__main__":

    threading.Thread(target=start_dashboard).start()
    threading.Thread(target=start_detection).start()
    threading.Thread(target=simulate_attack).start()
    threading.Thread(target=open_browser).start()

    while True:
        time.sleep(1)