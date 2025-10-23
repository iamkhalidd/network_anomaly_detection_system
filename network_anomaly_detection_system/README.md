
---

## 🧠 Real-Time Network Anomaly Detection System

A Python-based real-time **network anomaly detection system** that monitors live network activity using `psutil` and detects unusual behavior with `IsolationForest`.
When an anomaly is detected, the system automatically sends an **email alert** to the administrator.

---

### ⚙️ Features

* 📡 **Real-time monitoring** of network bytes sent/received and error rates
* 🤖 **Anomaly detection** using `IsolationForest` (machine learning)
* 📧 **Email alerts** sent instantly on suspicious activity
* 🔒 **Secure credentials** — email password stored as an environment variable
* 💻 Fully compatible with **PyCharm** and **Windows/Linux/macOS**

---

### 🗂️ Project Structure

```
fraud-detection-system/
│
├── main.py                 # Main program for live anomaly detection
├── network_baseline.csv    # Optional: baseline data (if used)
├── requirements.txt        # Python dependencies
└── README.md               # Project documentation
```

---

### 🧩 Requirements

Install the dependencies before running the project:

```bash
pip install pandas numpy scikit-learn psutil
```

If you plan to use the email alert system:

```bash
pip install secure-smtplib
```

---

### 🔑 Environment Variable Setup

For security, the email password is not hardcoded.
Set it in your **PyCharm Run Configuration** or terminal:

#### On Windows (PowerShell):

```bash
setx EMAIL_PASSWORD "your_app_password_here"
```

#### On macOS/Linux:

```bash
export EMAIL_PASSWORD="your_app_password_here"
```

Then in your code, this line retrieves it:

```python
SENDER_PASSWORD = os.getenv("EMAIL_PASSWORD")
```

---

### 🚀 How to Run the System

1. Clone the repository:

   ```bash
   git clone https://github.com/<your-username>/<your-repo-name>.git
   cd fraud-detection-system
   ```

2. Run the Python script:

   ```bash
   python main.py
   ```

3. The script will:

   * Collect live network data every 30 seconds
   * Detect anomalies using machine learning
   * Send an alert email if an anomaly is found

---

### 📬 Email Alert Example

When a network anomaly is detected, the admin receives an email like this:

```
Subject: Network Anomaly Alert

Anomalies detected:
Interface  Bytes_Sent  Bytes_Recv  Err_In  Err_Out  Anomaly
Wi-Fi      7234221     15452344    0       0       -1
```

---

### 🧠 Future Improvements

* Add baseline model training (`train_model.py`)
* Save trained model (`model.pkl`) for faster detection
* Integrate with dashboards for visual anomaly reports

---

### 👨‍💻 Author

**Khalid Adebiyi**
Cybersecurity & Python Developer
📧 [khalidadebiyi@gmail.com](mailto:khalidadebiyi@gmail.com)

---
