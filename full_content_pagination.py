from newsdataapi import NewsDataApiClient
from utils import API_KEY

# Latest endpoint: fetch the full article body (full_content=True) and walk
# multiple pages automatically. With paginate=True the client returns an
# ITERATOR of per-page response dicts instead of a single dict.
# Note: full_content and bulk pagination require a paid plan.
client = NewsDataApiClient(apikey=API_KEY)

try:
    pages = client.latest_api(
        q='space exploration',
        language='en',
        full_content=True,
        paginate=True,
        max_pages=2
    )

    print("Space News With Full Article Content (paginated)\n")
    for page_no, response in enumerate(pages, start=1):
        if response['status'] != "success":
            print("Error:", response['message'])
            break

        print(f"--- Page {page_no} ---")
        for article in response['results']:
            content = article.get('content') or article.get('description') or ''
            preview = content[:200].strip()
            print(f"• {article['title']}")
            print(f"  {article.get('source_name', '')} | {article['pubDate'][:10]}")
            print(f"  {preview}...\n")

except Exception as e:
    print("Failed:", str(e))
