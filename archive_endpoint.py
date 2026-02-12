from newsdataapi import NewsDataApiClient
from utils import API_KEY   

client = NewsDataApiClient(apikey=API_KEY)

try:
    response = client.archive_api(
        q='"chip war" OR "semiconductor" OR "export control" OR TSMC OR Huawei OR "CHIPS Act"',
        country='us,cn,tw',
        from_date='2024-07-01',
        to_date='2025-12-31',
        language='en',
        size=10
    )

    if response['status'] == "success":
        print("Semiconductor Geopolitics News – US, China, Taiwan (2018–2025)\n")
        for article in response['results']:
            print(f"    {article['title']}\n")
            print(f"   {article['pubDate'][:10]} (Country: {', '.join(article['country'])})")
            print(f"  {article['link']}\n")
    else:
        print("Error:", response['message'])

except Exception as e:
    print("Failed:", str(e))