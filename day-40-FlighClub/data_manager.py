import os
import requests
from requests.auth import HTTPBasicAuth
from dotenv import load_dotenv

load_dotenv()

class DataManager:

    def __init__(self):
        self._prices_endpoint = os.environ.get("SHEETY_PRICES_ENDPOINT")
        self._users_endpoint = os.environ.get("SHEETY_USERS_ENDPOINT")
        self._username = os.environ.get("SHEETY_USERNAME")
        self._password = os.environ.get("SHEETY_PASSWORD")
        self._authorize = HTTPBasicAuth(self._username, self._password)
        self.destination_data = {}
        self.customer_data = {}

    def get_destination_data(self):
        response = requests.get(self._prices_endpoint,
                                auth=self._authorize)
        print("From cache:", getattr(response, "from_cache", False))
        response.raise_for_status()
        data = response.json()
        self.destination_data = data["prices"]
        return self.destination_data

    # ==================== Updated the price in the spreadsheet ====================

    def update_lowest_price(self, row_id, new_price):
        """Update spreadsheet with new lowest price"""
        #new_data and dict of price based on the tab in spreadsheet
        new_data = {
            "price": {
                #then update the lowestPrice value to a bew_price
                "lowestPrice": new_price
            }
        }
        #Update the endpoint api based on the row_id
        response = requests.put(f"{self._prices_endpoint}/{row_id}", json=new_data, auth=self._authorize)
        response.raise_for_status()

    def get_customer_emails(self):
        response = requests.get(self._users_endpoint, auth=self._authorize)
        response.raise_for_status()
        data = response.json()
        self.customer_data = data["users"]
        return self.customer_data
