import os
import requests
from dotenv import load_dotenv

load_dotenv()

class DataManager:
    #This class is responsible for talking to the Google Sheet.
    SHEETY_USERS_ENDPOINT = os.environ.get("SHEETY_USERS_ENDPOINT")
    SHEETY_PRICES_ENDPOINT = os.environ.get("SHEETY_PRICES_ENDPOINT")
    SHEETY_BEARER_TOKEN = os.environ.get("SHEETY_BEARER_TOKEN")
    SHEETY_HEADER = {
        "Content-Type" : "application/json",
        "Authorization": f"Bearer {SHEETY_BEARER_TOKEN}",
    }

    def __init__(self):
        self.location_data = None
        self.destination_data = {}

    def get_destination_data(self):
        response = requests.get(
            url=DataManager.SHEETY_PRICES_ENDPOINT,
            headers=DataManager.SHEETY_HEADER
        )
        response.raise_for_status()
        # print(self.sheety_iata_fill_get_response.text)
        # print(response.json())
        data = response.json()
        return data
    def update_destination_codes(self):
        city =""
        new_data = {}
        for city in self.destination_data:
            new_data = {
                'price':{
                    'iataCode' : f"{city['iataCode']}"
                }
            }
            response = requests.put(url=f"{DataManager.SHEETY_PRICES_ENDPOINT}/{city['id']}",
                                    json=new_data,
                                    headers=DataManager.SHEETY_HEADER)
            try:
                response.raise_for_status()
                print(f"✅ Updated {city['city']} -> {city['iataCode']}")
            except requests.exceptions.HTTPError:
                print(f"❌ Failed to update {city['city']} -> {response.text}")
    def update_lowest_price(self, dest,old_price,object_id,lowest_price_now):
        new_data = {
            'price': {
                'lowestPrice': lowest_price_now
            }
        }
        response = requests.put(url=f"{DataManager.SHEETY_PRICES_ENDPOINT}/{object_id}",
                                json=new_data,
                                headers=DataManager.SHEETY_HEADER)
        try:
            response.raise_for_status()
            print(f"✅ Updated {dest}'s price from {old_price} -> {lowest_price_now}")
        except requests.exceptions.HTTPError:
            print(f"❌ Failed to update {dest}'s price from {old_price} -> {lowest_price_now}")

    def get_customer_emails(self):
        response = requests.get(
            url=DataManager.SHEETY_USERS_ENDPOINT,
            headers=DataManager.SHEETY_HEADER
        )
        response.raise_for_status()
        data = response.json()
        return data

# DM_TEST = DataManager()
# DM_TEST.get_destination_data()
