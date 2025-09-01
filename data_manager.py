import os
import requests


class DataManager:
    #This class is responsible for talking to the Google Sheet.
    SHEETY_PRICES_ENDPOINT = "https://api.sheety.co/78f79700181963b49299113292704526/copyOfFlightDeals/prices"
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
        data = response.json()['prices']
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

# DM_TEST = DataManager()

