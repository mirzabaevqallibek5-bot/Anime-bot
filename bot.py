import json
import time
import urllib.parse
import urllib.request

TOKEN = "9013367372:AAEp1SPzzzOQneplsLB8rpHz8d"
API = f"https://api.telegram.org/bot{TOKEN}/"


def call(method, **params):
    data = urllib.parse.urlencode(params).encode()
    with urllib.request.urlopen(API + method, data=data, timeout=60) as response:
        return json.load(response)["result"]


def reply(text):
    if text == "/start":
        return "Salom! Botimizga xush kelibsiz."
    if text == "/help":
        return "Buyruqlar: /start, /help"
    return f"Siz yozdingiz: {text}"


def main():
    offset = 0
    print("Bot ishga tushdi. To'xtatish: Ctrl+C")
    while True:
        try:
            for update in call("getUpdates", offset=offset, timeout=30):
                offset = update["update_id"] + 1
                message = update.get("message")
                if message and "text" in message:
                    call("sendMessage",
                         chat_id=message["chat"]["id"],
                         text=reply(message["text"]))
        except KeyboardInterrupt:
            break
        except Exception as error:
            print("Xato:", type(error).__name__, getattr(error, "code", ""))
            time.sleep(5)


if __name__ == "__main__":
    main()
