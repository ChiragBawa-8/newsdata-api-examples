from newsdataapi import NewsDataApiClient
from utils import API_KEY

# Crypto endpoint: filter by coin, AI-classified crypto tags and sentiment.
# tag accepts up to 10 crypto-specific tags (e.g. blockchain, regulation, defi).
client = NewsDataApiClient(apikey=API_KEY)

try:
    response = client.crypto_api(
        coin='btc,eth',
        tag='blockchain,regulation',
        sentiment='positive',
        language='en',
        size=10
    )

    if response['status'] == "success":
        print("Positive Crypto News – BTC/ETH tagged blockchain & regulation\n")
        for article in response['results']:
            print(f"• {article['title']}")
            print(f"  sentiment: {article.get('sentiment', 'n/a')} | "
                  f"tags: {', '.join(article.get('ai_tag') or []) or 'n/a'}")
            print(f"  {article.get('source_name', '')} | {article['pubDate'][:10]}")
            print(f"  {article['link']}\n")
    else:
        print("Error:", response['message'])

except Exception as e:
    print("Failed:", str(e))
