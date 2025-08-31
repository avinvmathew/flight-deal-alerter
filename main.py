#This file will need to use the DataManager,FlightSearch, FlightData, NotificationManager classes to achieve the program requirements.

from flight_search import FlightSearch
from data_manager import DataManager
from flight_data import FlightData
from notification_manager import NotificationManager

data_manager = DataManager()
sheet_data = data_manager.get_destination_data()
# flight_search = FlightSearch()

if sheet_data[0]['iataCode'] == "":
    update_instance = FlightSearch()
    for row in sheet_data:
        row['iataCode'] = update_instance.get_destination_code(row['city'])
    print(f"Sheet data : \n {sheet_data}")
    data_manager.destination_data = sheet_data
    data_manager.update_destination_codes()



























