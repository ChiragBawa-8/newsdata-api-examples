from newsdataapi import NewsDataApiClient
from utils import API_KEY

# Latest endpoint: pull breaking news from several countries and languages at once.
# country and language accept comma-separated lists (or Python lists).
client = NewsDataApiClient(apikey=API_KEY)

try:
    response = client.latest_api(
        q='election',
        country='us,gb,in',
        language='en',
        removeduplicate=True,
        size=10
    )

    if response['status'] == "success":
        print("Election News Across US, UK & India\n")
        for article in response['results']:
            countries = ', '.join(article.get('country') or [])
            print(f"• {article['title']}")
            print(f"  {article.get('source_name', '')} | {article['pubDate'][:10]} | {countries}")
            print(f"  {article['link']}\n")
    else:
        print("Error:", response['message'])

except Exception as e:
    print("Failed:", str(e))
