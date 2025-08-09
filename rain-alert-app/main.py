from dotenv import load_dotenv
import requests
import os

load_dotenv()

LAT=10.315699
LNG=123.885437
URL= os.getenv("API_KEY")



try:
    response = requests.get(url=URL)
except Exception as e:
    print(f"Error occured: {e}")
else:
    data = response.json()
    print(data)

