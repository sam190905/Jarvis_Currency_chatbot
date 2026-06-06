# 💱 Jarvis Currency Chatbot

A smart currency conversion chatbot built using **Dialogflow**, **Flask**, and the **ExchangeRate API**. The chatbot understands natural language queries and instantly converts currencies using real-time exchange rates.

## 🚀 Features

* Natural language currency conversion
* Dialogflow intent recognition
* Real-time exchange rates
* Flask webhook integration
* Secure API key management using `.env`
* Easy to extend with additional chatbot features

## 🛠️ Tech Stack

* Python 3
* Flask
* Dialogflow
* ExchangeRate API
* Requests
* Python-dotenv

## 📂 Project Structure

```text
Jarvis_Currency_chatbot/
│
├── app.py
├── .env
├── requirements.txt
├── README.md
└── chatbot/                 # Virtual environment (optional)
```

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/sam190905/Jarvis_Currency_chatbot.git
cd Jarvis_Currency_chatbot
```

### 2. Create a Virtual Environment

```bash
python3 -m venv chatbot
source chatbot/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root:

```env
EXCHANGE_RATE_API_KEY=YOUR_API_KEY_HERE
```

## ▶️ Running the Application

```bash
python app.py
```

The Flask server will start on:

```text
http://127.0.0.1:5000
```

## 🔗 Dialogflow Webhook Setup

1. Open Dialogflow Console.
2. Navigate to **Fulfillment**.
3. Enable Webhook.
4. Enter your Flask webhook URL.
5. Save changes.
6. Link your intents to the webhook.

## 💬 Example Queries

### User

```text
Convert 100 USD to INR
```

### Bot

```text
100 USD is equal to 8300.25 INR
```

### User

```text
How much is 50 EUR in GBP?
```

### Bot

```text
50 EUR is equal to 42.15 GBP
```

## 📡 API Endpoint

### POST /

The webhook receives requests from Dialogflow in JSON format.

Example:

```json
{
  "queryResult": {
    "parameters": {
      "unit-currency": {
        "amount": 100,
        "currency": "USD"
      },
      "currency-name": "INR"
    }
  }
}
```

## 🔒 Security

API keys are stored securely using environment variables and are excluded from version control through `.gitignore`.

Example `.gitignore`:

```gitignore
.env
__pycache__/
chatbot/
```

## 🔮 Future Enhancements

* Cryptocurrency conversion
* Historical exchange rates
* Multi-language support
* Voice-based interaction
* Weather and news intents
* AI-powered conversational responses

## 👨‍💻 Author

Samarth Purant

GitHub: https://github.com/sam190905

