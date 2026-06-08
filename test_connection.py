from bot.client import get_client

client = get_client()

balance = client.futures_account_balance()

for item in balance:
    if item["asset"] == "USDT":
        print(item)