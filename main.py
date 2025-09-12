#This file will need to use the DataManager,FlightSearch, FlightData, NotificationManager classes to achieve the program requirements.

from flight_search import FlightSearch
from data_manager import DataManager
from flight_data import FlightData
from notification_manager import NotificationManager

ORIGIN_CITY_CODE = "LON"

data_manager = DataManager()
sheet_data = data_manager.get_destination_data()
sheet_data_inside = sheet_data['prices']
cheapest_data = {item['iataCode'] : [item['lowestPrice'], item['id']] for item in sheet_data_inside }
print(cheapest_data)
# print(sheet_data)

flight_search = FlightSearch()

if sheet_data_inside[0]['iataCode'] == "":
    update_instance = FlightSearch()
    for row in sheet_data_inside:
        row['iataCode'] = update_instance.get_destination_code(row['city'])
    print(f"Sheet data : \n {sheet_data}")
    data_manager.destination_data = sheet_data
    data_manager.update_destination_codes()

#email multiple customers
cust_emails = data_manager.get_customer_emails()['users']
cust_email_list = [cust['email'] for cust in cust_emails]

for dest,data in cheapest_data.items():
    full_flight_data = flight_search.get_flight_deals(ORIGIN_CITY_CODE,dest)
    cheapest_flight_data = full_flight_data['data'][0]
    lowest_price_now = cheapest_flight_data['price']['total']
    if float(lowest_price_now) < float(data[0]):
        # change price in sheet
        data_manager.update_lowest_price(dest,data[0],data[1],lowest_price_now)
        # structure data
        # alert user

        flight_data_structure = FlightData(full_flight_data)
        alert_message = flight_data_structure.create_message()

        telegram_notification = NotificationManager()
        telegram_notification.send_flight_alert(alert_message)

        #send message to customers
        telegram_notification.send_email_alert_to_customers(alert_message,cust_email_list)































