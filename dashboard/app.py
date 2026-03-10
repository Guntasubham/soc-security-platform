import sys
import os
import json
import pandas as pd
import plotly.express as px
from flask import Flask, render_template

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.attack_map import generate_attack_map

app = Flask(__name__)

base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

alerts_file = os.path.join(base_dir,"data","alerts.json")
logs_file = os.path.join(base_dir,"logs","auth.log")
intel_file = os.path.join(base_dir,"config","suspicious_ips.txt")


@app.route("/")
def dashboard():

    alerts=[]

    if os.path.exists(alerts_file):

        with open(alerts_file) as f:

            for line in f:

                alerts.append(json.loads(line))

    df=pd.DataFrame(alerts)

    if len(df)==0:

        attack_chart=""
        ip_chart=""
        total=0

    else:

        attack_chart=px.histogram(df,x="attack",title="Attack Types",template="plotly_dark").to_html(full_html=False)

        ip_chart=px.histogram(df,x="ip",title="Attacking IPs",template="plotly_dark").to_html(full_html=False)

        total=len(df)

    return render_template("dashboard.html",attack_chart=attack_chart,ip_chart=ip_chart,total=total)


@app.route("/alerts")
def alerts():

    alerts=[]

    if os.path.exists(alerts_file):

        with open(alerts_file) as f:

            for line in f:

                alerts.append(json.loads(line))

    return render_template("alerts.html",alerts=alerts)


@app.route("/logs")
def logs():

    lines=[]

    if os.path.exists(logs_file):

        with open(logs_file) as f:

            lines=f.readlines()

    return render_template("logs.html",logs=lines[-50:])


@app.route("/intel")
def intel():

    ips=[]

    if os.path.exists(intel_file):

        with open(intel_file) as f:

            ips=f.readlines()

    return render_template("threat_intel.html",intel=ips)


@app.route("/map")
def map_view():

    generate_attack_map()

    map_path=os.path.join(base_dir,"dashboard","attack_map.html")

    with open(map_path) as f:

        return f.read()


if __name__=="__main__":

    app.run(debug=True)