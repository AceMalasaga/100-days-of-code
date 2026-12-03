import os
import smtplib
from dotenv import load_dotenv

load_dotenv()
class NotificationManager:

    def __init__(self):
        self._email = (os.getenv("EMAIL") or "").strip()
        self._password = os.getenv("PASSWORD")
        self._to_send = (os.getenv("TO_SEND") or "").strip()

    def send_email(self, price, origin, destination, outbound, inbound, emails):
        message_body = f"-Low Price Alert! Only £{price} to fly from {origin} to {destination}, on {outbound} to {inbound}."
        subject = "Discounted Alert"

        with smtplib.SMTP('smtp.gmail.com')as connection:
            connection.starttls()
            connection.login(user=self._email, password=self._password)
            email_message = f"Subject: {subject}\n\n{message_body}".encode("utf-8")
            for email in emails:
                connection.sendmail(from_addr=self._email, to_addrs=email, msg=email_message)


