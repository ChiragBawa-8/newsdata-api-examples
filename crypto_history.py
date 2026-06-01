from newsdataapi import NewsDataApiClient
from utils import API_KEY

# Crypto endpoint: the crypto feed also supports a historical date range
# via from_date / to_date (availability depends on your plan).
client = NewsDataApiClient(apikey=API_KEY)

try:
    response = client.crypto_api(
        coin='btc',
        from_date='2025-01-01',
        to_date='2025-03-31',
        language='en',
        size=10
    )

    if response['status'] == "success":
        print("Bitcoin News – Q1 2025\n")
        for article in response['results']:
            print(f"• {article['title']}")
            print(f"  {article.get('source_name', '')} | {article['pubDate'][:10]}")
            print(f"  {article['link']}\n")
    else:
        print("Error:", response['message'])

except Exception as e:
    print("Failed:", str(e))
