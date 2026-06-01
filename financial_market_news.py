from newsdataapi import NewsDataApiClient
from utils import API_KEY

# Market endpoint: business/financial news that can be filtered by stock
# ticker (symbol) and organization, with sentiment for quick signal reads.
client = NewsDataApiClient(apikey=API_KEY)

try:
    response = client.market_api(
        q='earnings',
        symbol='AAPL,MSFT',
        language='en',
        sentiment='positive',
        size=10
    )

    if response['status'] == "success":
        print("Positive Market News – Apple & Microsoft earnings\n")
        for article in response['results']:
            print(f"• {article['title']}")
            print(f"  sentiment: {article.get('sentiment', 'n/a')} | "
                  f"org: {', '.join(article.get('ai_org') or []) or 'n/a'}")
            print(f"  {article.get('source_name', '')} | {article['pubDate'][:10]}")
            print(f"  {article['link']}\n")
    else:
        print("Error:", response['message'])

except Exception as e:
    print("Failed:", str(e))
