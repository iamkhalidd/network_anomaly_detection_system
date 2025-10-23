import os
import time
import smtplib
import pandas as pd
import numpy as np
from sklearn.ensemble import IsolationForest
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import psutil
from datetime import datetime

# -------- CONFIGURATION --------
ADMIN_EMAIL = "khalidadebiyi@gmail.com"
SENDER_EMAIL = "khalidadebiyi0@gmail.com"
# ⚠️ Use environment variable for password (set it in PyCharm or your system)
SENDER_PASSWORD = os.getenv("EMAIL_PASSWORD")

SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587
BASELINE_FILE = "network_baseline.csv"

# -------- FUNCTION DEFINITIONS --------

def get_network_data():
    """Collect real-time network statistics (packets, bytes, errors, etc.)."""
    stats = psutil.net_io_counters(pernic=True)
    data = []
    for iface, values in stats.items():
        data.append([iface, values.bytes_sent, values.bytes_recv, values.errin, values.errout])
    return pd.DataFrame(data, columns=["Interface", "Bytes_Sent", "Bytes_Recv", "Err_In", "Err_Out"])

def collect_baseline_data(duration=60):
    """Collect baseline network data for the given duration (seconds)."""
    print(f"Collecting baseline network data for {duration} seconds...")
    all_data = []
    start_time = time.time()

    while time.time() - start_time < duration:
        df = get_network_data()
        all_data.append(df)
        time.sleep(5)  # sample every 5 seconds

    baseline = pd.concat(all_data)
    baseline.to_csv(BASELINE_FILE, index=False)
    print("✅ Baseline data collected and saved as", BASELINE_FILE)
    return baseline

def train_model(baseline_df):
    """Train the Isolation Forest model on baseline (normal) data."""
    clf = IsolationForest(contamination=0.05, random_state=42)
    numeric_df = baseline_df[["Bytes_Sent", "Bytes_Recv", "Err_In", "Err_Out"]]
    clf.fit(numeric_df)
    print("✅ Model trained successfully on baseline data")
    return clf

def detect_anomalies(df, model):
    """Detect anomalies using a pre-trained Isolation Forest model."""
    numeric_df = df[["Bytes_Sent", "Bytes_Recv", "Err_In", "Err_Out"]]
    preds = model.predict(numeric_df)
    df["Anomaly"] = preds
    anomalies = df[df["Anomaly"] == -1]
    return anomalies

def send_email(subject, body):
    """Send an alert email to the admin."""
    msg = MIMEMultipart()
    msg["From"] = SENDER_EMAIL
    msg["To"] = ADMIN_EMAIL
    msg["Subject"] = subject
    msg.attach(MIMEText(body, "plain"))

    if not SENDER_PASSWORD:
        print("⚠️  Email password not set in environment variables.")
        return

    try:
        with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
            server.starttls()
            server.login(SENDER_EMAIL, SENDER_PASSWORD)
            server.send_message(msg)
        print("📧 Email alert sent successfully!")
    except Exception as e:
        print(f"❌ Error sending email: {e}")

# -------- MAIN PROGRAM --------

def main():
    print("🚀 Starting real-time network anomaly detection system...\n")

    # Load or create baseline
    if not os.path.exists(BASELINE_FILE):
        baseline_df = collect_baseline_data(duration=60)  # collect 1 min baseline
    else:
        baseline_df = pd.read_csv(BASELINE_FILE)
        print("✅ Loaded existing baseline data")

    model = train_model(baseline_df)

    # Continuous monitoring
    while True:
        current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        df = get_network_data()
        anomalies = detect_anomalies(df, model)

        print(f"\n[{current_time}] Checking network activity...")

        if not anomalies.empty:
            report = anomalies.to_string(index=False)
            print("⚠️  Anomaly detected! Sending alert...")
            send_email("Network Anomaly Alert", f"Anomalies detected:\n{report}")
        else:
            print("No anomalies detected.")
        time.sleep(30)

if __name__ == "__main__":
    main()
