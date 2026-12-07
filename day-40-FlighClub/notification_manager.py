import os
import smtplib
from dotenv import load_dotenv

load_dotenv()
class NotificationManager:

    def __init__(self):
        self._email = (os.getenv("EMAIL") or "").strip()
        self._password = os.getenv("PASSWORD")
        self._to_send = (os.getenv("TO_SEND") or "").strip()

    def send_email(self, emails_list, email_message):
        with smtplib.SMTP('smtp.gmail.com')as connection:
            connection.starttls()
            connection.login(user=self._email, password=self._password)
            for email in emails_list:
                connection.sendmail(from_addr=self._email, to_addrs=email, msg=email_message)


