class FlightData:
    #This class is responsible for structuring the flight data.
    # Can be used to create multiple objects, of flight prices to destination, compare their prices to get the cheapest
    # flight but ,for now using the first offer from the returned json because it appears to be the cheapest.
    # Also message creation is done here , can also be done on notification manager.
    def __init__(self, flight_details):
        self.departure = flight_details['data'][0]['itineraries'][0]['segments'][0]['departure']['iataCode']
        self.arrival = flight_details['data'][0]['itineraries'][0]['segments'][0]['arrival']['iataCode']
        self.cheapest_price = flight_details['data'][0]['price']['total']
        self.no_of_seats_left = flight_details['data'][0]['numberOfBookableSeats']
        self.duration = flight_details['data'][0]['itineraries'][0]['duration']
        self.date, self.time = flight_details['data'][0]['itineraries'][0]['segments'][0]['departure']['at'].split("T")

    def create_message(self):
        message_body = (
            f"✈️ *Flight Deal Alert!* ✈️\n\n"
            f"📍 *From:* {self.departure}\n"
            f"🏁 *To:* {self.arrival}\n"
            f"💰 *Price:* £/GBP{self.cheapest_price}\n"
            f"🪑 *Seats Left:* {self.no_of_seats_left}\n"
            f"🕒 *Duration:* {self.duration}\n"
            f"📅 *Departure Date:* {self.date}\n"
            f"⏰ *Departure Time:* {self.time}\n\n"
            f"🚀 Hurry! Book your seats before they’re gone! 🔥"
        )
        return message_body

    def structure_data(self):
        pass

    # def no_data_returned(self):
    #     self.departure = "N/A"
    #     self.arrival = "N/A"
    #     self.cheapest_price = "N/A"
    #     self.no_of_seats_left = "N/A"
    #     self.duration = "N/A"
    #     self.date = "N/A"
    #     self.time = "N/A"



