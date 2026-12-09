from playwright.sync_api import sync_playwright
from playwright.sync_api import TimeoutError as PlaywrightTimeoutError
from playwright.sync_api import Error as PlaywrightError
import re


def classify_match_status(status, match_details):
    status_lower = status.lower()

    # Detect cricket scores with overs
    pattern = r"\d+-\d+\s*\(\d+(?:\.\d+)?\)"
    score_detected = re.search(pattern, match_details)

    if "won by" in status_lower or "match drawn" in status_lower:
        return "COMPLETED"
    elif "abandoned" in status_lower or "no result" in status_lower:
        return "ABANDONED"
    elif "stumps" in status_lower or "lunch" in status_lower or "tea break" in status_lower:
        return "PAUSED"
    elif "delayed" in status_lower or "rain delay" in status_lower:
        return "DELAYED"
    elif "day" in status_lower and "session" in status_lower:
        return "LIVE"
    elif "opt to" in status_lower:
        if score_detected:
            return "LIVE"
        else:
            return "TOSS COMPLETED"
    elif "match starts" in status_lower:
        return "UPCOMING"
    else:
        return "UNKNOWN"



with sync_playwright() as p:
    browser = p.chromium.launch(channel="chromium", headless=False)  # Launch the browser in non-headless mode
    try:
        browser_context = browser.new_context()
        page = browser_context.new_page()

        response = page.goto("https://www.cricbuzz.com/cricket-match/live-scores")

        if response:
            print(f"HTTP Status Code: {response.status}")

            if response.status == 403:
                raise Exception("Cricbuzz denied browser access (HTTP 403).")
            elif response.status >= 400:
                raise Exception(f"HTTP error: {response.status}")

        match_selector = 'a.w-full.flex.flex-col.p-3.gap-1[href^="/live-cricket-scores/"][title]'
        match_cards = page.locator(match_selector)

        match_cards.first.wait_for(
            state="visible",
            timeout=60000
        )
        total_matches = match_cards.count()

        print("=" * 50)
        print("CRICBUZZ SCORE REPORT")
        print("=" * 50)
        print(f"Total Matches: {total_matches}\n")

        live_match_found = False

        for index in range(total_matches):
            match_card = match_cards.nth(index)
            match_title = match_card.get_attribute("title")
            match_details = match_card.inner_text()

            lines = match_details.strip().splitlines()
            match_status = lines[-1] if lines else "unknown"
            
            print(f"Match {index + 1}: {match_title}")
            print(f"Details:\n{match_details}")
            print(f"Match Status: {match_status}")
            classification = classify_match_status(match_status, match_details)
            if classification == "LIVE":
                live_match_found = True
            print(f"classification: {classification}")
            print("-" * 40)

        if not live_match_found:
            print("No live cricket matches detected at the moment.")
            print("Please check again later.")
        else:
            print("Live cricket match detected successfully.")

        page.screenshot(path="score.png", full_page=True)
        print("full page screenshot saved successfully")

        match_cards.first.screenshot(path="first_match.png")
        print("first match screenshot saved successfully")

    except PlaywrightTimeoutError as e:
        print(f"Element not found or not visible within timeout: {e}")

        print(f"Page URL: {page.url}")
        print(f"Page Title: {page.title()}")

        page.screenshot(
            path="debug_screenshot.png",
            full_page=True
        )

        print("Debug screenshot saved successfully")
        
    except PlaywrightError as e:
        print(f"Playwright error occurred: {e}")
    except Exception as e:
        print(f"Unexpected error occurred: {e}")
    finally:
        browser.close()
        print("Browser closed successfully")