from flask import Flask, request
from dotenv import load_dotenv
import requests
import os

load_dotenv()  

app = Flask(__name__)

API_KEY = os.getenv("EXCHANGE_RATE_API_KEY")

@app.route('/', methods=['POST'])
def index():
    data = request.get_json()

    amount = data['queryResult']['parameters']['unit-currency']['amount']
    source = data['queryResult']['parameters']['unit-currency']['currency']
    target = data['queryResult']['parameters']['currency-name']

    rate = get_conversion_factor(source, target)

    if rate is None:
        return {
            "fulfillmentText": "Sorry, I could not retrieve the exchange rate."
        }

    converted_amount = amount * rate

    return {
        "fulfillmentText": f"{amount} {source} is equal to {converted_amount:.2f} {target}"
    }

def get_conversion_factor(source, target):
    url = f"https://v6.exchangerate-api.com/v6/{API_KEY}/latest/{source}"

    response = requests.get(url)
    data = response.json()

    if data["result"] != "success":
        return None

    return data["conversion_rates"].get(target)

if __name__ == "__main__":
    app.run(debug=True)