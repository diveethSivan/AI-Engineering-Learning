
import requests
from bs4 import BeautifulSoup

URL = "https://www.bbc.com/news"

HEADERS = {
    "User-Agent": "Mozilla/5.0"
}

SELECTOR = 'h2[data-testid="card-headline"]'
MAX_HEADLINES = 5


def fetch_headlines():

    try:
        response = requests.get(
            URL,
            headers=HEADERS,
            timeout=10
        )

        if response.status_code != 200:
            print(f"Failed to fetch website. HTTP Status: {response.status_code}")
            return []

        soup = BeautifulSoup(response.text, "html.parser")

        items = soup.select(SELECTOR)

        unique_headlines = []
        seen = set()

        for item in items:

            headline = " ".join(
                item.get_text(separator=" ", strip=True).split()
            )

            if not headline:
                continue

            if headline in seen:
                continue

            seen.add(headline)
            unique_headlines.append(headline)

            if len(unique_headlines) == MAX_HEADLINES:
                break

        return unique_headlines

    except requests.exceptions.Timeout:
        print("Request timed out. Please try again.")
        return []

    except requests.exceptions.ConnectionError:
        print("Unable to connect to the news website.")
        return []

    except requests.exceptions.RequestException as error:
        print(f"Request failed: {error}")
        return []


def main():

    headlines = fetch_headlines()

    if not headlines:
        print("No headlines found.")
        return

    for index, headline in enumerate(headlines, start=1):
        print(f"{index}. {headline}")

    if len(headlines) < MAX_HEADLINES:
        print(f"\nOnly {len(headlines)} unique headlines were available.")


if __name__ == "__main__":
    main()
