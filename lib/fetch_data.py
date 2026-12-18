import requests

from lib.generate_log import generate_log

API_URL = "https://jsonplaceholder.typicode.com/posts/1"


def fetch_data(url=API_URL):
    """Fetch JSON from a public API using the third-party `requests` package."""
    try:
        response = requests.get(url, timeout=10)
    except requests.RequestException as exc:
        print(f"Request failed: {exc}")
        return {}
    if response.status_code == 200:
        return response.json()
    return {}


if __name__ == "__main__":
    post = fetch_data()
    title = post.get("title", "No title found")
    print("Fetched Post Title:", title)
    generate_log(["Fetched post from API", f"Title: {title}"])
