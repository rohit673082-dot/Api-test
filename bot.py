import requests
import json
import time

# ==============================
# CONFIGURATION
# ==============================
BOT_TOKEN = "8712118205:AAHLN2u395qcj84n1C--6xoH3fWxlELUpM4"   # 👉 Yaha apna bot token daalo
API_URL = "https://king-bronx-op.vercel.app/api/key-bronx/number"

BASE_URL = f"https://api.telegram.org/bot{BOT_TOKEN}/"

# ==============================
# FUNCTIONS
# ==============================

def get_updates(offset=None):
    url = BASE_URL + "getUpdates"
    params = {"timeout": 30, "offset": offset}
    response = requests.get(url, params=params)
    return response.json()

def send_message(chat_id, text):
    url = BASE_URL + "sendMessage"
    data = {
        "chat_id": chat_id,
        "text": text
    }
    requests.post(url, data=data)

def number_lookup(number):
    params = {
        "key": "demotg",
        "num": number
    }
    try:
        response = requests.get(API_URL, params=params)
        return response.json()
    except:
        return {"error": "API Error"}

# ==============================
# MAIN BOT LOOP
# ==============================

def main():
    update_id = None

    print("🤖 Bot Started...")

    while True:
        data = get_updates(update_id)

        if "result" in data:
            for item in data["result"]:
                update_id = item["update_id"] + 1

                if "message" in item:
                    message = item["message"]
                    chat_id = message["chat"]["id"]
                    text = message.get("text", "")

                    # START COMMAND
                    if text == "/start":
                        send_message(chat_id, "👋 Welcome!\n\nSend me any mobile number to get details.")

                    # NUMBER LOOKUP
                    elif text.isdigit():
                        send_message(chat_id, "🔍 Checking number...")

                        result = number_lookup(text)

                        formatted = json.dumps(result, indent=2)
                        send_message(chat_id, f"📱 Result:\n{formatted}")

                    else:
                        send_message(chat_id, "❌ Please send a valid number.")

        time.sleep(1)

# ==============================
# RUN
# ==============================

if __name__ == "__main__":
    main()
