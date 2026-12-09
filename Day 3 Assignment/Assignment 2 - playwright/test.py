from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(
        channel="chromium",
        headless=True
    )

    page = browser.new_page()

    response = page.goto("https://example.com")

    print(f"HTTP Status Code: {response.status}")
    print(f"Page Title: {page.title()}")

    browser.close()