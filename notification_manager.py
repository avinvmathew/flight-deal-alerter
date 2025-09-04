import os
import requests
from dotenv import load_dotenv

load_dotenv()

class NotificationManager:
    #This class is responsible for sending notifications with the deal flight details.
    def send_flight_alert(self,bot_message):
        # get bot token from telegram botfather official and chat id from browser json(look up google)
        bot_token = os.environ.get("TELEGRAM_BOT_TOKEN")
        bot_chatID = os.environ.get("TELEGRAM_BOT_CHAT_ID")
        send_text = 'https://api.telegram.org/bot' + bot_token + '/sendMessage?chat_id=' + bot_chatID + '&parse_mode=Markdown&text=' + bot_message

        response = requests.get(send_text)

        return response.json()