from newsdataapi import NewsDataApiClient
from utils import API_KEY

client = NewsDataApiClient(apikey=API_KEY)
try:
    response = client.crypto_api(
        coin='btc,eth',
        sentiment='positive'
    )

    if response['status'] == "success":
        print(print("Latest Positive-Sentiment Crypto News – Bitcoin & Ethereum\n"))
        for article in response['results']:
            print(f"• {article['title']}")
            print(f"  {article['source_name']} | {article['pubDate'][:10]}")
            print(f"  {article['link']}\n")
    else:
        print("Error:", response['message'])

except Exception as e:
    print("Failed:", str(e))