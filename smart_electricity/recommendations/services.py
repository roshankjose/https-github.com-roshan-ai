
import requests
import random
from datetime import datetime, timedelta

def get_nordpool_price():
    """
    Fetches the current electricity price from Nord Pool.
    
    NOTE: Real API requires authentication. 
    This is a simulation returning a random reasonable price between 5 and 30 cents/kWh.
    """
    # In a real scenario, we would cache this or fetch for the whole day.
    # url = "https://www.nordpoolgroup.com/api/marketdata/page/10"
    # params = {"currency": "EUR"}
    # response = requests.get(url, params=params)
    # data = response.json()
    
    # Mock return
    return round(random.uniform(5.0, 30.0), 2)

def get_fingrid_load():
    """
    Fetches the current electricity consumption in Finland from Fingrid.
    
    NOTE: Real API requires x-api-key header.
    Dataset ID 124 is for total consumption.
    """
    # url = "https://api.fingrid.fi/v1/variable/124/events/json"
    # headers = {"x-api-key": "YOUR_API_KEY"}
    # response = requests.get(url, headers=headers)
    
    # Mock return: Load typically between 6000 and 12000 MW
    return int(random.uniform(6000, 12000))

def get_advice(price, load):
    """
    Generates advice based on price and load.
    """
    if price < 10.0:
        return "Electricity is cheap. Good time to use appliances."
    elif price > 20.0:
        return "Electricity is expensive. Avoid heavy usage."
    else:
        return "Electricity price is normal."
