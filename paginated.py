import requests

def api_data_fetcher(base_url, params=None):
    page = 1
    params = params or {}

    while True:
        print(f"\nFetching Page {page}...")
        params["page"] = page

        response = requests.get(base_url, params=params)

        if response.status_code != 200:
            print("Error fetching data!")
            break

        data = response.json()

        if not data:
            print("No more data available.")
            break

        yield data
        page += 1


url = "https://api.github.com/repositories"

for page_data in api_data_fetcher(url):
    print(f"Items in this page: {len(page_data)}")

    for repo in page_data[:3]:
        print(repo["name"])

    input("\nPress Enter to load next page...")
