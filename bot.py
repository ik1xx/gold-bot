import time, requests, asyncio
from datetime import datetime
from telegram import Bot

BOT_TOKEN = "9277510430:AAFp0H3TC3cXHi9XnQJ92HMG4LERG0YX6dE"
CHANNEL_ID = "@gold_btc_signals_2027"

bot = Bot(token=BOT_TOKEN)

def get_btc():
    try:
        d = requests.get("https://api.coinbase.com/v2/prices/BTC-USD/spot", timeout=10).json()
        return float(d['data']['amount'])
    except:
        return 0

def get_gold():
    try:
        d = requests.get("https://data-asg.goldprice.org/db/XAUUSD.json", timeout=10).json()
        return float(d['items'][0]['curr'])
    except:
        return 0

def is_gold_open():
    return datetime.now().weekday() not in [5, 6]

async def send(text):
    try:
        await bot.send_message(chat_id=CHANNEL_ID, text=text)
        print("تم الارسال للقناة")
    except Exception as e:
        print(f"خطأ ارسال: {e}")

async def check_and_send():
    btc = get_btc()
    print(f"فحص كل دقيقة - BTC: {btc}")
    if is_gold_open():
        gold = get_gold()
        print(f"GOLD: {gold}")
    else:
        print("الذهب مسكر سبت وأحد")

async def main():
    await send("🟢 البوت اشتغل - يراقب السوق كل دقيقة - صفقات قوية فقط 4/5")
    while True:
        await check_and_send()
        await asyncio.sleep(60)

if __name__ == "__main__":
    asyncio.run(main())
