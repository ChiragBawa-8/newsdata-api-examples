from newsdataapi import NewsDataApiClient
from utils import API_KEY

# Count endpoint: get how many articles match a query over time WITHOUT
# pulling the articles themselves — ideal for trend/volume analytics.
# from_date and to_date are required; interval can be 'all', 'day' or 'hour'.
client = NewsDataApiClient(apikey=API_KEY)

try:
    response = client.count_api(
        from_date='2025-05-01',
        to_date='2025-05-31',
        q='artificial intelligence',
        language='en',
        interval='day'
    )

    if response['status'] == "success":
        results = response.get('results') or []
        print("Daily Article Volume – 'artificial intelligence' (May 2025)\n")
        for row in results:
            bucket = row.get('date') or row.get('datetime') or row.get('day') or ''
            count = row.get('count', row.get('articles', ''))
            print(f"  {bucket}: {count}")
        total = response.get('totalResults') or response.get('aggregate')
        if total:
            print(f"\nTotal: {total}")
    else:
        print("Error:", response['message'])

except Exception as e:
    print("Failed:", str(e))
