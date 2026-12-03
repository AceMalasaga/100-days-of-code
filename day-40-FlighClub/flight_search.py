import os
from dotenv import load_dotenv
import requests

load_dotenv()
class FlightSearch:
    def __init__(self):
        #Make the api private by just putting "_"
        self._api_key = os.environ.get('SERPAPI_API_KEY')
        self._serpapi_api_key = os.environ.get('SERAPI_API_ENDPOINT')

    def check_flights(self, origin_city_code, destination_city_code, from_time, to_time, is_direct=True):
        """Check the flight and submit the query configuration"""
        params = {
            "engine": "google_flights",
            "departure_id": origin_city_code,
            "arrival_id": destination_city_code,
            "outbound_date": from_time,
            "return_date": to_time,
            "type": "1",
            "adults": "1",
            "currency": "GBP",
            "stops": "1" if is_direct else "0",
            "api_key": self._api_key,
        }

        #save the response in the variable
        response = requests.get(url=self._serpapi_api_key, params=params)
        #Check the status of the response
        response.raise_for_status()
        #Check the response if not equal to 200 (success) trigger the conditional statement then return none
        if response.status_code != 200:
            print(f"check_flights() response code: {response.status_code}")
            return None

        #If conditional statement is false, it means success and convert it into json
        data = response.json()

        #Check again if the response contains error then print it and return None
        if "error" in data:
            print(f"API error: {data['error']}")
            return None
        return data