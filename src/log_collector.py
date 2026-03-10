import time

def monitor_log(file):

    with open(file,"r") as f:

        f.seek(0,2)

        while True:

            line = f.readline()

            if not line:
                time.sleep(1)
                continue

            yield line