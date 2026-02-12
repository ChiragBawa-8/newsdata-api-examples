from newsdataapi import NewsDataApiClient
from utils import API_KEY   

client = NewsDataApiClient(apikey=API_KEY)

try:
    response = client.latest_api(
        domainurl='bbc.com'
    )

    if response['status'] == "success":
        print("Domain specific news\n")
        for article in response['results']:
            print(f"  {article['title']}")
            print(f"  {article['source_name']} | {article['pubDate'][:10]}")
            print(f"  {article['link']}\n")
    else:
        print("Error:", response['message'])

except Exception as e:
    print("Failed:", str(e))