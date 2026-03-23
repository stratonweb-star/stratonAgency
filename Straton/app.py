import smtplib
import csv
import time
import random
from email.mime.text import MIMEText

# load inboxes
inboxes = []

with open("inboxes.csv") as f:
    reader = csv.DictReader(f)
    for row in reader:
        inboxes.append(row)

# load leads
with open("leads.csv") as f:
    leads = list(csv.DictReader(f))

smtp_server = "smtp.gmail.com"
port = 587

for i, lead in enumerate(leads):

    inbox = inboxes[i % len(inboxes)]

    server = smtplib.SMTP(smtp_server, port)
    server.starttls()
    server.login(inbox["email"], inbox["password"])

    name = lead["name"]
    email = lead["email"]
    company = lead["company"]

    subject = f"Quick idea for {company}"

    message = f"""
Hi {name},

I came across {company} and had an idea that might help generate more leads.

Would you be open to a quick 5-minute chat?

Best,
Your Name
"""

    msg = MIMEText(message)
    msg["Subject"] = subject
    msg["From"] = inbox["email"]
    msg["To"] = email

    try:
        server.sendmail(inbox["email"], email, msg.as_string())
        print(f"Sent to {email} from {inbox['email']}")

    except Exception as e:
        print("Error:", e)

    server.quit()

    # random delay
    time.sleep(random.randint(45,120))