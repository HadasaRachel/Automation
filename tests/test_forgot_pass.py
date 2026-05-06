from pages.forgot_password_page import ForgotPasswodPage
import imaplib
import email

import smtplib
from email.mime.text import MIMEText

EMAIL = "ydbyd0573@gmail.com"
PASSWORD = "YDbyd05731@#"

def test_forgot_pass(driver):
    page = ForgotPasswodPage(driver)
    page.put_email()
    mail = imaplib.IMAP4_SSL("imap.gmail.com")
    mail.login(EMAIL, PASSWORD)
    mail.select("inbox")
    status, messages = mail.search(None, "ALL")
    mail_ids = messages[0].split()
    latest_email_id = mail_ids[-1]
    status, msg_data = mail.fetch(latest_email_id, "(RFC822)")
    raw_email = msg_data[0][1]
    msg = email.message_from_bytes(raw_email)
    subject = msg["subject"]
    print("Subject:", subject)

def send_email():
    msg = MIMEText("Test forgot password")
    msg["Subject"] = "Forgot Password"
    msg["From"] = "test@mailtrap.io"
    msg["To"] = "receiver@mailtrap.io"

    server = smtplib.SMTP("sandbox.smtp.mailtrap.io", 587)
    server.starttls()
    server.login("USERNAME", "PASSWORD")
    server.sendmail(msg["From"], msg["To"], msg.as_string())
    server.quit()
