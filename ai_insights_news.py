from newsdataapi import NewsDataApiClient
from utils import API_KEY

# Latest endpoint: showcase NewsData.io's AI-enriched fields.
# Each article ships with sentiment, AI tags, region, organization and keywords.
client = NewsDataApiClient(apikey=API_KEY)

try:
    response = client.latest_api(
        q='artificial intelligence',
        language='en',
        sentiment='negative',
        size=10
    )

    if response['status'] == "success":
        print("AI News With Negative Sentiment (AI-enriched fields)\n")
        for article in response['results']:
            print(f"• {article['title']}")
            print(f"  sentiment : {article.get('sentiment', 'n/a')}")
            print(f"  ai_tag    : {', '.join(article.get('ai_tag') or []) or 'n/a'}")
            print(f"  ai_region : {', '.join(article.get('ai_region') or []) or 'n/a'}")
            print(f"  ai_org    : {', '.join(article.get('ai_org') or []) or 'n/a'}")
            print(f"  keywords  : {', '.join(article.get('keywords') or []) or 'n/a'}")
            print(f"  {article['link']}\n")
    else:
        print("Error:", response['message'])

except Exception as e:
    print("Failed:", str(e))
