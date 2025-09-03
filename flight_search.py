import os
import requests
from dotenv import load_dotenv
from datetime import datetime, timedelta

load_dotenv()

class FlightSearch:
    #This class is responsible for talking to the Flight Search API.
    # class level constants
    AMADEUS_API = os.environ.get("AMADEUS_API_KEY")
    AMADEUS_SECRET = os.environ.get("AMADEUS_API_SECRET")
    AMADEUS_OAUTH_TOKEN_ENDPOINT = "https://test.api.amadeus.com/v1/security/oauth2/token"
    AMADEUS_ENDPOINT = "https://test.api.amadeus.com/v2/shopping/flight-offers"
    IATA_ENDPOINT = "https://test.api.amadeus.com/v1/reference-data/locations"

    def __init__(self):
        self.access_token = None
        self.destination = None
        self.get_oauth()
        self.a_header = {
            "Authorization": f"Bearer {self.access_token}",
            "Content-Type": "application/json",
        }

    # for oauth
    def get_oauth(self):
        """Function to get the access key(oauth) to get access each time the program runs."""
        o_header = {
            "Content-Type": "application/x-www-form-urlencoded",
        }
        o_body = {
            "grant_type": "client_credentials",
            "client_id": FlightSearch.AMADEUS_API,
            "client_secret": FlightSearch.AMADEUS_SECRET,
        }
        oauth_post_response = requests.post(
                                            url=FlightSearch.AMADEUS_OAUTH_TOKEN_ENDPOINT,
                                            headers=o_header,
                                            data=o_body
                                    )
        oauth_post_response.raise_for_status()
        # print(oauth_post_response.text)
        self.access_token = oauth_post_response.json()['access_token']
        # print(f"Access token = {self.access_token}")
    def get_flight_deals(self, destination):
        # getting data
        tomorrow = (datetime.today() + timedelta(days=1)).strftime("%Y-%m-%d")
        two_months_later = (datetime.today() + timedelta(days=60)).strftime("%Y-%m-%d")
        six_months_later = (datetime.today() + timedelta(days=180)).strftime("%Y-%m-%d")
        a_params = {
            "originLocationCode": "LON",
            "destinationLocationCode": destination,
            "departureDate": tomorrow,
            "returnDate" : two_months_later,
            "adults" : 1,
            "currencyCode" : "GBP",
            "maxPrice": 2500,
            "max" : 10,
        }
        # print(f"Access token in get_deals = {self.access_token}")
        print(f"Getting cheapest prices from LON -> {destination}")
        a_get_response = requests.get(url=FlightSearch.AMADEUS_ENDPOINT, headers=self.a_header, params=a_params)
        a_get_response.raise_for_status()
        # print(a_get_response.json())
        cheapest_data = a_get_response.json()['data'][0]
        cheapest_price = cheapest_data['price']['total']
        print(f"Cheapest price from LON -> {destination} = {cheapest_price} £/GBP")
        # print(a_get_response.text)
        return cheapest_data
    def get_destination_code(self, city_name):
        query_params = {
            "keyword": city_name,
            "subType": "CITY",
        }
        # print(self.a_header)
        response = requests.get(url= FlightSearch.IATA_ENDPOINT,
                                params= query_params,
                                headers= self.a_header)
        response.raise_for_status()
        code = response.json()['data'][0]['iataCode']
        print(f"Airport code for {city_name} : {code}")
        return code

# FS_test = FlightSearch()
# FS_test.get_flight_deals("TYO")
# FS_test.get_destination_code("Mumbai")
