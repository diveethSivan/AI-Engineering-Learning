import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import json
import time
from pathlib import Path
from datetime import datetime, timezone
from urllib.robotparser import RobotFileParser

BASE_URL = "https://www.tn.gov.in/scheme_list.php?dep_id=Mg=="

DATA_DIR = Path(__file__).resolve().parent / "data"

REQUEST_DELAY = 3

MAX_SCHEMES = None

USER_AGENT = "GovernmentSchemeKGRAG"


def fetch_html(url):
    response = requests.get(
        url,
        timeout=30,
        headers={"User-Agent": USER_AGENT}
    )

    response.raise_for_status()

    return response.text, response.url


def extract_scheme_links(html, base_url):
    soup = BeautifulSoup(html, "html.parser")

    links = soup.select("ul#content a[href]")

    schemes = []
    seen_urls = set()

    for link in links:
        scheme_name = link.get_text(strip=True)
        relative_url = link.get("href")

        if not scheme_name or not relative_url:
            continue

        if not relative_url.startswith("scheme_details.php?"):
            continue

        absolute_url = urljoin(base_url, relative_url)

        if absolute_url in seen_urls:
            continue

        seen_urls.add(absolute_url)

        schemes.append({
            "scheme_name": scheme_name,
            "source_url": absolute_url
        })

    return schemes

def extract_scheme_details(html, source_url):
    soup = BeautifulSoup(html, "html.parser")

    table = soup.select_one("table.ng-table")

    if table is None:
        raise ValueError("Scheme details table not found")

    scheme_details = {
        "source_url": source_url
    }

    rows = table.select("tr")

    for row in rows:
        cells = row.find_all("td", recursive=False)

        if len(cells) != 2:
            continue

        field_name = cells[0].get_text(" ", strip=True)
        field_value = cells[1].get_text(" ", strip=True)

        field_name = field_name.rstrip(":").strip()

        if not field_name:
            continue

        scheme_details[field_name] = field_value or None

    return scheme_details

def load_crawl_policy():
    robots_url = urljoin(BASE_URL, "/robots.txt")

    response = requests.get(
        robots_url,
        timeout=30,
        headers={"User-Agent": USER_AGENT}
    )

    robots = RobotFileParser()
    robots.set_url(robots_url)

    if response.status_code == 404:
        print("Warning: robots.txt not found.")
        print("Continuing with conservative crawling settings.")

        robots.parse([
            "User-agent: *",
            "Disallow:"
        ])

        return robots

    response.raise_for_status()

    robots.parse(response.text.splitlines())

    print("Crawling policy loaded successfully.")

    return robots

def crawl_schemes(schemes, robots):
    successful_schemes = []
    failed_schemes = []

    delay = max(
        REQUEST_DELAY,
        robots.crawl_delay(USER_AGENT) or 0
    )

    total = len(schemes)

    for index, scheme in enumerate(schemes, start=1):

        name = scheme["scheme_name"]
        url = scheme["source_url"]

        print(f"\n[{index}/{total}] Processing: {name}")

        try:
            if not robots.can_fetch(USER_AGENT, url):
                raise ValueError("Crawling disallowed by robots.txt")

            time.sleep(delay)

            html, final_url = fetch_html(url)

            details = extract_scheme_details(
                html,
                final_url
            )

            if not details.get("Scheme Title/Name"):
                raise ValueError("Scheme title is missing")

            if not details.get("Concerned Department"):
                raise ValueError("Department is missing")

            details["scraped_at"] = datetime.now(
                timezone.utc
            ).isoformat()

            successful_schemes.append(details)

            print("Extraction successful")

        except (requests.exceptions.RequestException, ValueError) as e:

            failed_schemes.append({
                "scheme_name": name,
                "source_url": url,
                "error": str(e)
            })

            print("Extraction failed:", e)

            if isinstance(e, requests.exceptions.HTTPError):
                if e.response.status_code in (403, 429, 503):
                    print("Stopping crawl due to server response.")
                    break

    return successful_schemes, failed_schemes

def save_json(data, filename):
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    file_path = DATA_DIR / filename

    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(
            data,
            file,
            indent=4,
            ensure_ascii=False
        )

    print(f"Data saved to: {file_path}")


def main():
    try:
        robots = load_crawl_policy()

        if not robots.can_fetch(USER_AGENT, BASE_URL):
            print("Listing page crawling is disallowed.")
            return

        html, final_url = fetch_html(BASE_URL)

        schemes = extract_scheme_links(html, final_url)

        print("Total Schemes Found:", len(schemes))

        if not schemes:
            print("No schemes found.")
            return

        selected_schemes = (
            schemes[:MAX_SCHEMES]
            if MAX_SCHEMES is not None
            else schemes
        )

        successful, failed = crawl_schemes(
            selected_schemes,
            robots
        )

        save_json(successful, "schemes_raw.json")
        save_json(failed, "crawl_errors.json")

        print("\n========== CRAWL SUMMARY ==========")
        print("Discovered:", len(schemes))
        print("Selected:", len(selected_schemes))
        print("Successful:", len(successful))
        print("Failed:", len(failed))
        print(
            "Not attempted:",
            len(selected_schemes) - len(successful) - len(failed)
        )

    except (requests.exceptions.RequestException, ValueError) as e:
        print("Crawler Error:", e)


if __name__ == "__main__":
    main()
