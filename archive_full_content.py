from newsdataapi import NewsDataApiClient
from utils import API_KEY

# Archive endpoint: search historical news in a category with sentiment
# filtering. The archive depth depends on your plan (6 months / 2 years / 5 years).
client = NewsDataApiClient(apikey=API_KEY)

try:
    response = client.archive_api(
        q='interest rate',
        category='business',
        country='us',
        language='en',
        sentiment='negative',
        from_date='2025-01-01',
        to_date='2025-06-30',
        size=10
    )

    if response['status'] == "success":
        print("Historical Business News – 'interest rate', negative sentiment (H1 2025)\n")
        for article in response['results']:
            print(f"• {article['title']}")
            print(f"  {article.get('source_name', '')} | {article['pubDate'][:10]} | "
                  f"{article.get('sentiment', 'n/a')}")
            print(f"  {article['link']}\n")
    else:
        print("Error:", response['message'])

except Exception as e:
    print("Failed:", str(e))
