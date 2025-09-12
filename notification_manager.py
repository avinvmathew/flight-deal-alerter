import os
import requests
from dotenv import load_dotenv
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

load_dotenv()

class NotificationManager:
    #This class is responsible for sending notifications with the deal flight details.
    def __init__(self):
        self.sender_email = os.environ.get("SENDER_EMAIL")
        self.sender_password = os.environ.get("SENDER_PASSWORD")
    def send_flight_alert(self,bot_message):
        # get bot token from telegram botfather official and chat id from browser json(look up google)
        bot_token = os.environ.get("TELEGRAM_BOT_TOKEN")
        bot_chatID = os.environ.get("TELEGRAM_BOT_CHAT_ID")
        send_text = 'https://api.telegram.org/bot' + bot_token + '/sendMessage?chat_id=' + bot_chatID + '&parse_mode=Markdown&text=' + bot_message

        response = requests.get(send_text)

        return response.json()
    def send_email_alert_to_customers(self,message,users):
        with smtplib.SMTP(host="smtp.gmail.com",port=587) as connection:
            connection.starttls()
            connection.login(user=self.sender_email, password=self.sender_password)
            for email in users:
                # Create MIME message (UTF-8 safe)
                msg = MIMEMultipart()
                msg["From"] = self.sender_email
                msg["To"] = email
                msg["Subject"] = f"✈️ Flight Deal Alert! ✈️"
                # Add body (UTF-8 encoding)
                msg.attach(MIMEText(message, "plain", "utf-8"))
                connection.sendmail(
                    from_addr=self.sender_email,
                    to_addrs=email,
                    msg=msg.as_string()
                )
        print("Message sent!")
