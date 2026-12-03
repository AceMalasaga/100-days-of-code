class FlightData:

    def __init__(self, price, origin_airport, destination_airport, out_date, return_date, stops):
        #Initialize the params
        self.price = price
        self.origin_airport = origin_airport
        self.destination_airport = destination_airport
        self.out_date = out_date
        self.return_date = return_date
        self.stops = stops

def find_cheapest_flight(data, return_date):
    """Check the flight data for cheapest flight"""

    if data is None or (not data.get("best_flights") and not data.get("other_flights")):
        print("No flights available")
        return FlightData("N/A", "N/A", "N/A",
                          "N/A", "N/A", "N/A")

    all_flights = data.get("best_flights", []) + data.get("other_flights", [])

    cheapest_flight = FlightData("N/A", "N/A", "N/A", "N/A", "N/A", "N/A")
    lowest_price = None

    try:
        first_flight = all_flights[0]
        lowest_price = first_flight["price"]
    except KeyError:
        print("--- No price available for flight. ---")
    else:
        origin = first_flight["flights"][0]["departure_airport"]["id"]
        destination = first_flight["flights"][-1]["arrival_airport"]["id"]
        out_date = first_flight["flights"][0]["departure_airport"]["time"]
        num_stop = len(first_flight["flights"]) - 1

        cheapest_flight = FlightData(lowest_price, origin, destination, out_date, return_date, num_stop)

    for flight in all_flights:
        try:
            price = flight["price"]
        except KeyError:
            print("--- No price available for flight. ---")
            continue
        if price < lowest_price:
            lowest_price = price
            origin = flight["flights"][0]["departure_airport"]["id"]
            destination = flight["flights"][-1]["arrival_airport"]["id"]
            out_date = flight["flights"][0]["departure_airport"]["time"]
            num_stop = len(flight["flights"]) - 1

            cheapest_flight = FlightData(lowest_price, origin, destination, out_date, return_date, num_stop)

    return cheapest_flight
