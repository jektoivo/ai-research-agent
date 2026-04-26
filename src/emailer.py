import smtplib
from email.mime.text import MIMEText
import os

def send_email(content):
    msg = MIMEText(content)
    msg["Subject"] = "Viikon tutkimusuutiset: AI & organisatorinen oppiminen"
    msg["From"] = os.getenv("EMAIL_USER")
    msg["To"] = os.getenv("EMAIL_USER")

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(
            os.getenv("EMAIL_USER"),
            os.getenv("EMAIL_PASS")
        )
        server.send_message(msg)
