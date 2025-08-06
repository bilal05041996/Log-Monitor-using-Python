import smtplib
from email.mime.text import MIMEText
from configparser import ConfigParser

# Load and read the config file
config = ConfigParser()
config.read('config.ini')

# Load settings into variables
log_file = config['DEFAULT']['LogFile']
keywords = config['DEFAULT']['Keywords'].split(',')

email_from = config['EMAIL']['From']
email_to = config['EMAIL']['To']
smtp_server = config['EMAIL']['SMTPServer']
smtp_port = int(config['EMAIL']['SMTPPort'])
smtp_user = config['EMAIL']['SMTPUser']
smtp_pass = config['EMAIL']['SMTPPass']

# Function to check logs
def check_logs():
    matches = []
    with open(log_file, 'r') as file:
        for line in file:
            if any(keyword.lower() in line.lower() for keyword in keywords):
                matches.append(line.strip())
    return matches

# Function to send email
def send_email(log_lines):
    body = "\n".join(log_lines)
    msg = MIMEText(body)
    msg['Subject'] = 'Log Alert: Issues Found in Logs'
    msg['From'] = email_from
    msg['To'] = email_to

    with smtplib.SMTP(smtp_server, smtp_port) as server:
        server.starttls()
        server.login(smtp_user, smtp_pass)
        server.send_message(msg)

# Main script
if __name__ == "__main__":
    logs = check_logs()
    if logs:
        send_email(logs)
        print(f"Alert sent. {len(logs)} issues found")
    else:
        print("No issues are found in logs")

