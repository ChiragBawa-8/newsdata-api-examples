from newsdataapi import NewsDataApiClient
from utils import API_KEY

# Sources endpoint: discover which publishers NewsData.io indexes.
# Great first call to learn what domains/source_ids you can filter on later.
client = NewsDataApiClient(apikey=API_KEY)

try:
    response = client.sources_api(
        country='us',
        category='technology',
        language='en'
    )

    if response['status'] == "success":
        sources = response.get('results') or response.get('sources') or []
        print(f"Technology News Sources in the US ({len(sources)} found)\n")
        for source in sources:
            print(f"• {source.get('name', source.get('id', ''))}")
            print(f"  id: {source.get('id', '')} | url: {source.get('url', '')}")
            print(f"  categories: {', '.join(source.get('category') or []) or 'n/a'}\n")
    else:
        print("Error:", response['message'])

except Exception as e:
    print("Failed:", str(e))
