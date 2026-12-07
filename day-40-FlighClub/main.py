#This file will need to use the DataManager,FlightSearch, FlightData, NotificationManager classes to achieve the program requirements.
import requests_cache
from pprint import pprint
from datetime import datetime,timedelta
from data_manager import DataManager
from flight_search import FlightSearch
from flight_data import find_cheapest_flight
from notification_manager import NotificationManager

# ==================== Conserve requests ====================
cache_lifetime = timedelta(minutes=60)

requests_cache.install_cache(
    cache_name="flight_cache",
    backend="sqlite",
    urls_expire_after={
        #First * Any characters before, dot is to separate subdomain, Domain to match, and second * Any characters after like /search
        # "*.sheety.co*": requests_cache.DO_NOT_CACHE,
        # "*.serpapi.com*": 3600,
        "*": cache_lifetime,
    }
)

# ==================== Talk to Sheety ====================
data_manager = DataManager()
sheet_data = data_manager.get_destination_data()
sheety_customers = data_manager.get_customer_emails()
customers_email = [row["whatIsYourEmail?"] for row in sheety_customers]

# ========== Set the dates ==========
tomorrow = datetime.now() + timedelta(days=1)
six_months_from_today = datetime.now() + timedelta(days=(6 * 30))

# ==============Do a flight Search ===============
flight_search = FlightSearch()
pprint(flight_search)

# ==================== Search all the destinations ====================
ORIGIN_CITY_IATA = "LHR"

for destination in sheet_data:
    pprint(f"Getting flights for {destination['city']}!")
    flights = flight_search.check_flights(
        ORIGIN_CITY_IATA,
        destination["iataCode"],
        tomorrow.strftime("%Y-%m-%d"),
        six_months_from_today.strftime("%Y-%m-%d"),
    )

    # ============== get the data and filter ==========
    cheapest_flight = find_cheapest_flight(flights, six_months_from_today.strftime("%Y-%m-%d"))
    pprint(f"Found cheapest flight: {cheapest_flight}")
    pprint(f"{destination['city']}: GBP {cheapest_flight.price}")

    # ==================== Search for indirect flight if N/A ====================
    if cheapest_flight.price == "N/A":
        print(f"No direct flight to {destination['city']}. Looking for indirect flights...")
        stopover_flights = flight_search.check_flights(
            ORIGIN_CITY_IATA,
            destination["iataCode"],
            tomorrow.strftime("%Y-%m-%d"),
            six_months_from_today.strftime("%Y-%m-%d"),
            False
        )
        cheapest_flight = find_cheapest_flight(stopover_flights , six_months_from_today.strftime("%Y-%m-%d"))
        print(f"Cheapest indirect flight price is: GBP {cheapest_flight.price}")

    if cheapest_flight.price != "N/A" and cheapest_flight.price < destination['lowestPrice']:
        data_manager.update_lowest_price(destination["id"], cheapest_flight.price)
        if cheapest_flight.stops == 0:
            message = f"Low price alert! Only GBP {cheapest_flight.price} to fly from {cheapest_flight.origin_airport}-{cheapest_flight.destination_airport}, from {cheapest_flight.out_date} to {cheapest_flight.return_date}."
        else:
            message = f"Low price alert! Only GBP {cheapest_flight.price} to fly from {cheapest_flight.origin_airport}-{cheapest_flight.destination_airport}, from {cheapest_flight.out_date} to {cheapest_flight.return_date}. This flight has {cheapest_flight.stops} stop(s) via {', '.join(cheapest_flight.via_city)}."
        pprint(f"Lower price flight found to {destination['city']}!")
        
        notification_manager = NotificationManager()
        notification_manager.send_email(cheapest_flight.price,
                                        cheapest_flight.origin_airport,
                                        cheapest_flight.destination_airport,
                                        cheapest_flight.out_date,
                                        cheapest_flight.return_date,
                                        customers_email)

