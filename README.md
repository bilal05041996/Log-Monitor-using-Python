# 🔍 Log Monitor with Email Alert

A simple Python script to monitor a log file (e.g., `/var/log/syslog`) for critical keywords like `error`, `fail`, or `critical`. If any match is found, an alert email is sent to the configured email address.

---

## 🚀 Features

- Monitors any log file (configurable)
- Searches for specific keywords (configurable)
- Sends alert emails via SMTP (e.g., Gmail)
- Simple configuration using a `config.ini` file

---

## 🛠 Technologies Used

- Python 3
- smtplib (for email)
- email.mime
- configparser

---

## 📁 Project Structure

python_log_monitor/
│
├── log_monitor.py # Main script to check logs and send email
├── config.ini # Configuration file for log path and email settings
└── README.md # This file


---

## ⚙️ How to Use

1. **Clone or copy the project folder**
2. **Edit the `config.ini` file** to set:
   - Log file path
   - Keywords to search
   - Email settings (Gmail SMTP works)
3. **Run the script:**
   ```bash
   python3 log_monitor.py

