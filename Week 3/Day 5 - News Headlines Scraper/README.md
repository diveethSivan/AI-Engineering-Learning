# News Headlines Scraper – Python Web Scraping

## Project Overview

A lightweight Python-based web scraping application that automatically retrieves the top five unique news headlines from the BBC News website and displays them in the terminal.

The application uses Requests for HTTP communication and BeautifulSoup for HTML parsing, with additional capabilities for whitespace normalization, duplicate removal, response validation and network exception handling.

Developed as part of the Social Eagle AI Engineering Program – Week 3, Day 5.

## Problem Statement

Manually visiting news websites to collect headlines is a repetitive process.

This project demonstrates how web scraping can automate information retrieval from websites by identifying relevant HTML elements, extracting meaningful content and presenting clean, structured output.

## Objectives

- Fetch news website content using Python.
- Inspect and understand website HTML structure.
- Identify and validate reliable CSS selectors.
- Extract news headlines using BeautifulSoup.
- Normalize unnecessary whitespace.
- Remove empty and duplicate headlines.
- Preserve the original headline order.
- Display the first five unique headlines.
- Gracefully handle HTTP and network failures.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Requests | HTTP communication |
| BeautifulSoup4 | HTML parsing and data extraction |
| CSS Selectors | Identifying relevant HTML elements |
| JavaScript | Selector validation in browser console |
| Chrome DevTools | Website inspection |
| VS Code | Development environment |
| GitHub | Version control and documentation |

## Data Source

- Website: BBC News
- URL: https://www.bbc.com/news
- Data Type: Publicly available news headlines
- Extraction Method: HTML parsing using BeautifulSoup

## Application Architecture

```mermaid
flowchart TD
    A[Start Application] --> B[Send HTTP GET Request]
    B --> C{HTTP Status 200?}
    C -->|No| D[Handle HTTP Error]
    C -->|Yes| E[Parse HTML using BeautifulSoup]
    E --> F[Extract Headline Elements]
    F --> G[Normalize Whitespace]
    G --> H[Remove Empty Headlines]
    H --> I[Remove Duplicate Headlines]
    I --> J[Select First Five Unique Headlines]
    J --> K[Print Numbered Headlines]
    K --> L[End Application]
    D --> L
```

## Implementation Approach

### 1. Website Inspection

Before implementing the Python script, the BBC News website was manually inspected using Chrome DevTools to identify the HTML elements containing news headlines.

The identified HTML structure was:

```html
<h2 data-testid="card-headline">
    News Headline
</h2>
```

Instead of relying on dynamically generated CSS class names, the `data-testid` attribute was selected as a more readable and potentially stable selector.

### 2. CSS Selector Identification

The following CSS selector was identified:

```css
h2[data-testid="card-headline"]
```

This selector specifically targets headline elements containing the `card-headline` attribute value.

### 3. Browser Console Validation

The selector was validated using JavaScript in Chrome DevTools before implementing the Python application.

Count matching headline elements:

```javascript
document.querySelectorAll(
    'h2[data-testid="card-headline"]'
).length
```

Extract headline text:

```javascript
Array.from(
    document.querySelectorAll(
        'h2[data-testid="card-headline"]'
    )
).map(element => element.textContent.trim())
```

Extract the first five matching headlines:

```javascript
Array.from(
    document.querySelectorAll(
        'h2[data-testid="card-headline"]'
    )
).map(element => element.textContent.trim()).slice(0, 5)
```

Browser validation successfully identified 48 matching headline elements.

### 4. HTTP Request and Response Validation

The application sends an HTTP GET request to BBC News using the Requests library.

```python
response = requests.get(
    URL,
    headers=HEADERS,
    timeout=10
)
```

Key considerations:

- Browser-like User-Agent header.
- Request timeout configuration.
- HTTP status code validation before parsing.
- Graceful handling of unsuccessful requests.

### 5. HTML Parsing

BeautifulSoup converts the raw HTML response into a searchable document structure.

```python
soup = BeautifulSoup(response.text, "html.parser")

items = soup.select(SELECTOR)
```

The Python application successfully identified 48 matching headline elements during the initial extraction test.

This confirmed that the headlines were available directly in the HTTP response without requiring browser-based JavaScript execution.

### 6. Data Cleaning and Normalization

The application removes leading, trailing and repeated internal whitespace.

```python
headline = " ".join(
    item.get_text(separator=" ", strip=True).split()
)
```

Empty headlines are skipped:

```python
if not headline:
    continue
```

### 7. Duplicate Removal

A combination of Python lists and sets is used to remove duplicate headlines while preserving the original website order.

```python
unique_headlines = []
seen = set()
```

Duplicate detection:

```python
if headline in seen:
    continue

seen.add(headline)
unique_headlines.append(headline)
```

The set provides efficient membership checking, while the list preserves headline ordering.

### 8. Early Loop Termination

The application stops processing additional headline elements once five unique headlines have been collected.

```python
if len(unique_headlines) == MAX_HEADLINES:
    break
```

This avoids unnecessary text processing after the required number of headlines has been obtained.

### 9. Exception Handling

The application implements exception handling for:

- Request timeouts.
- Network connection failures.
- Other request-related exceptions.
- Unsuccessful HTTP responses.
- Empty extraction results.
- Fewer than five available unique headlines.

### 10. Terminal Output

The extracted headlines are displayed using Python's `enumerate()` function.

```python
for index, headline in enumerate(headlines, start=1):
    print(f"{index}. {headline}")
```

## Application Functions

| Function | Responsibility |
|---|---|
| `fetch_headlines()` | Fetch, validate, parse, clean and extract headlines |
| `main()` | Execute the application and display results |

The application uses the standard Python entry point:

```python
if __name__ == "__main__":
    main()
```

This allows the module to be imported into other Python applications without automatically executing the main function.

## Key Features

- Automated news headline extraction.
- Live website data retrieval at execution time.
- CSS selector-based HTML extraction.
- HTTP response validation.
- Browser-like User-Agent configuration.
- Whitespace normalization.
- Empty headline filtering.
- Order-preserving duplicate removal.
- Early loop termination.
- Network exception handling.
- Clean and numbered terminal output.
- Single-file implementation.
- No API keys required.
- No browser automation required for the tested website response.
- No dependency on Large Language Models.

## Sample Output

```text
1. Russia resumes strikes across Ukraine after ceasefire ends
2. Finland accuses Russia of new airspace violation, days after shooting down suspected missile
3. Pope Leo prays for children in Ukraine, Gaza and Sudan in Christmas blessing
4. Rescuers search for survivors after deadly Ecuador landslides
5. Cockroaches, memes and cricket: What got India talking in 2026
```

The above output was captured during successful application
execution on 26 December 2026.

Actual headlines will change depending on the latest content
available on BBC News.

## Execution Results

| Metric | Result |
|---|---|
| HTTP Status Code | 200 |
| Browser Selector Matches | 48 |
| Python Selector Matches | 48 |
| Final Headlines Displayed | 5 |
| Duplicate Headlines in Final Output | 0 |
| Empty Headlines in Final Output | 0 |
| Original Headline Order | Preserved |
| Browser Automation Required | No |
| LLM API Calls | 0 |
| LLM Token Consumption | 0 |
| Normal Application Execution | Successful |

The browser and Python selector counts were recorded during
initial validation. The final application was subsequently
executed successfully and returned five numbered headlines.

## Testing and Validation

| Test Scenario | Status |
|---|---|
| Website connectivity | Passed |
| HTTP 200 response | Passed |
| Browser CSS selector validation | Passed |
| BeautifulSoup headline extraction | Passed |
| Five numbered headlines | Passed |
| Final terminal output | Passed |
| Duplicate removal logic | Implemented |
| Empty headline handling | Implemented |
| Whitespace normalization | Implemented |
| Fewer than five headlines | Implemented |
| HTTP error handling | Implemented |
| Network timeout handling | Implemented |
| Connection failure handling | Implemented |

Dedicated edge-case tests for exceptional scenarios are
planned as a future enhancement.

## Project Structure

```text
Day 5 - News Headlines Scraper/
│
├── headlines.py
├── requirements.txt
├── README.md
│
└── screenshots/
    ├── html_inspection.png
    ├── selector_validation.png
    └── terminal_output.png
```

## Installation and Setup

### Prerequisites

- Python 3
- pip package manager
- Internet connection
- VS Code or another Python development environment

### Step 1: Navigate to the Project Directory

```powershell
cd "Week 3\Day 5 - News Headlines Scraper"
```

### Step 2: Create a Virtual Environment

If an existing virtual environment is not available:

```powershell
python -m venv venv
```

### Step 3: Activate the Virtual Environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

macOS or Linux:

```bash
source venv/bin/activate
```

If using an existing root-level virtual environment, activate
that environment instead.

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

The requirements.txt file contains:

```text
requests==2.34.2
beautifulsoup4==4.15.0
```

### Step 5: Execute the Application

```bash
python headlines.py
```

The application retrieves the latest available headlines
and displays the first five unique results in the terminal.

## Screenshots

### Website HTML Inspection

![HTML Inspection](screenshots/html_inspection.png)

### CSS Selector Validation

![Selector Validation](screenshots/selector_validation.png)

### Successful Terminal Output

![Terminal Output](screenshots/terminal_output.png)

## Why Requests and BeautifulSoup Instead of Selenium?

The BBC News headlines were available directly in the HTML
response received by the Requests library during testing.

Therefore, browser automation tools such as Selenium or
Playwright were not necessary for this implementation.

| Feature | Requests + BeautifulSoup | Selenium |
|---|---|---|
| Browser Required | No | Yes |
| JavaScript Execution | No | Yes |
| Resource Consumption | Generally lower | Generally higher |
| Setup Complexity | Lower | Higher |
| Static HTML Extraction | Supported | Supported |
| Dynamic JavaScript Content | Limited | Supported |

If the website changes to client-side JavaScript rendering,
browser automation or an authorized data API may be
considered.

The architectural decision was to use the simplest technology
that satisfies the actual requirements.

## Why No LLM Was Used

This use case involves deterministic operations:

- HTTP communication.
- HTML parsing.
- Text extraction.
- Data cleaning.
- Duplicate removal.
- Output formatting.

These operations can be implemented reliably using
traditional Python programming.

Introducing an LLM would add unnecessary cost, latency and
complexity without providing meaningful benefits for the
current requirements.

## Responsible Web Scraping

Responsible scraping practices should include:

- Reviewing the website's robots.txt and terms of use.
- Respecting website access restrictions.
- Avoiding excessive HTTP requests.
- Using appropriate request timeouts.
- Avoiding collection of private or sensitive information.
- Respecting copyright and content ownership.
- Not bypassing website security or access controls.

This application performs a single HTTP request per normal
execution and extracts only publicly displayed headline text.

All extracted news content belongs to its respective owners.

## Current Limitations

- The application depends on the availability of BBC News.
- Changes to the website's HTML structure may break the CSS selector.
- The application cannot execute client-side JavaScript.
- Only a single news website is currently supported.
- The output is limited to terminal display.
- Duplicate detection is based on normalized exact text matching.
- Headlines are selected based on HTML document order,
  not an independent news importance ranking.
- Automated unit tests are not yet implemented.

## Future Enhancements

- Support multiple news websites.
- Extract article URLs and publication timestamps.
- Extract news categories.
- Export headlines to JSON and CSV files.
- Implement configurable headline limits.
- Add retry mechanisms with exponential backoff.
- Implement structured logging.
- Add automated unit and integration tests.
- Detect website HTML structure changes.
- Implement semantic duplicate detection.
- Build a Streamlit-based news dashboard.
- Expose headlines through a FastAPI REST API.
- Implement scheduled headline collection using n8n.
- Send daily news digests through email or Slack.
- Integrate optional AI-powered news summarization.
- Build a searchable news knowledge base.

## Key Learnings

- Understanding website HTML structure.
- Inspecting HTML elements using Chrome DevTools.
- Identifying reliable CSS selectors.
- Validating selectors using JavaScript.
- Understanding server-rendered and client-rendered content.
- Fetching website data using HTTP requests.
- Parsing HTML using BeautifulSoup.
- Implementing text cleaning and normalization.
- Using Python lists and sets for ordered deduplication.
- Improving processing efficiency through early termination.
- Handling HTTP and network exceptions.
- Organizing Python code using reusable functions.
- Selecting appropriate technologies based on requirements.

## Conclusion

This project demonstrates the fundamentals of web scraping,
automated data extraction and deterministic data processing
using Python.

The application successfully retrieves and displays five
unique news headlines from BBC News without requiring
manual data collection, browser automation or AI models.

It also establishes a foundation for more advanced
applications involving automated data ingestion, news
aggregation, knowledge base creation and RAG systems.

## Author

**Diveeth S**

SAP Business Process Consultant | AI Engineering Learner

Developed as part of the Social Eagle AI Engineering
learning journey.

## Acknowledgements

- Social Eagle – AI Engineering Program
- BBC News – Public News Content Source
- Python Open Source Community