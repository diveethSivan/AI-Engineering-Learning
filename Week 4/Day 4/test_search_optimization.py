import os
import json
import ast
import tiktoken

from pydantic import field_validator
from dotenv import load_dotenv, find_dotenv
from crewai.tools import BaseTool
from crewai_tools import SerperDevTool
from pydantic import BaseModel, Field
from typing import Type

load_dotenv(find_dotenv())

print("Required libraries imported successfully.")
print("Serper API Key Configured:",
      bool(os.getenv("SERPER_API_KEY")))

# Initialize Serper search tool
search_tool = SerperDevTool(
    search_type="news",
    n_results=10
)

# Retrieve raw search response
raw_response = search_tool.run(
    search_query="Latest technology news today"
)

# Inspect response
print("\n===== RAW RESPONSE ANALYSIS =====")
print("Response Data Type:", type(raw_response))
print("Response Length:", len(raw_response))

# Preview the first 1000 characters
print("\n===== RESPONSE PREVIEW =====")
print(str(raw_response)[:1000])

message = "Artificial Intelligence"

print(message[:10])

# Extract news articles
news_articles = raw_response.get("news", [])

print("\n===== NEWS ARTICLE ANALYSIS =====")
print("Top Level Keys:", list(raw_response.keys()))
print("News Data Type:", type(news_articles))
print("Total News Articles:", len(news_articles))
print("Serper Credits:", raw_response.get("credits", 0))

# Initialize empty list
cleaned_articles = []

# Iterate through news articles
for article in news_articles:

    # Extract only the required fields
    cleaned_article = {
        "title": article.get("title", ""),
        "link": article.get("link", ""),
        "snippet": article.get("snippet", ""),
        "date": article.get("date", ""),
        "source": article.get("source", "")
    }

    # Append cleaned article to the list
    cleaned_articles.append(cleaned_article)

# Display cleaned articles
print("\n===== CLEANED NEWS ARTICLES =====")
print(json.dumps(cleaned_articles, indent=4, ensure_ascii=False))

print("\nTotal Cleaned Articles:", len(cleaned_articles))

# Convert both responses into compact JSON strings
raw_json = json.dumps(
    raw_response,
    ensure_ascii=False,
    separators=(",", ":")
)

cleaned_json = json.dumps(
    cleaned_articles,
    ensure_ascii=False,
    separators=(",", ":")
)

# Calculate payload sizes in bytes
raw_size = len(raw_json.encode("utf-8"))
cleaned_size = len(cleaned_json.encode("utf-8"))

# Calculate payload reduction
bytes_saved = raw_size - cleaned_size

reduction_percentage = (
    (bytes_saved / raw_size) * 100
    if raw_size > 0 else 0
)

# Display optimization metrics
print("\n===== PAYLOAD OPTIMIZATION METRICS =====")

print(f"Original Payload Size: {raw_size:,} bytes")
print(f"Optimized Payload Size: {cleaned_size:,} bytes")
print(f"Bytes Saved: {bytes_saved:,} bytes")

print(f"Original Payload: {raw_size / 1024:.2f} KB")
print(f"Optimized Payload: {cleaned_size / 1024:.2f} KB")

print(f"Payload Reduction: {reduction_percentage:.2f}%")

# Identify the configured model
model_name = os.getenv("MODEL", "openai/gpt-4.1-mini")
model_name = model_name.removeprefix("openai/")

# Initialize the tokenizer
encoding = tiktoken.encoding_for_model(model_name)

# Calculate token counts
raw_tokens = len(encoding.encode_ordinary(raw_json))
cleaned_tokens = len(encoding.encode_ordinary(cleaned_json))

# Calculate token savings
tokens_saved = raw_tokens - cleaned_tokens

token_reduction = (
    (tokens_saved / raw_tokens) * 100
    if raw_tokens > 0 else 0
)

# Display token optimization metrics
print("\n===== TOKEN OPTIMIZATION METRICS =====")

print("Model:", model_name)
print(f"Original Tokens: {raw_tokens:,}")
print(f"Optimized Tokens: {cleaned_tokens:,}")
print(f"Tokens Saved: {tokens_saved:,}")
print(f"Token Reduction: {token_reduction:.2f}%")

class NewsSearchInput(BaseModel):

    search_query: str = Field(
        ...,
        min_length=1,
        description=(
            "A search query used to retrieve relevant "
            "technology news articles."
        )
    )

    @field_validator("search_query", mode="before")
    @classmethod
    def validate_search_query(cls, value):

        if isinstance(value, str):
            return value.strip()

        return value

# Valid input
valid_input = NewsSearchInput(
    search_query="Latest artificial intelligence news"
)

print("Validated Input:", valid_input)

print("Dictionary Output:", valid_input.model_dump())

# Invalid input
try:
    invalid_input = NewsSearchInput(
        search_query=""
    )

except ValueError as error:
    print("\nValidation Error:")
    print(error)
    

class OptimizedNewsSearchTool(BaseTool):

    name: str = "Optimized Technology News Search"

    description: str = (
        "Search for recent technology news articles. "
        "Returns article titles, links, snippets, "
        "reported publication dates and publisher names. "
        "Use this tool to research technology news "
        "and major industry developments."
    )

    args_schema: Type[BaseModel] = NewsSearchInput

    def _run(self, search_query: str) -> str:

        # Validate input
        validated_input = NewsSearchInput(
            search_query=search_query
        )

        # Initialize Serper search tool
        search_tool = SerperDevTool(
            search_type="news",
            n_results=10
        )

        # Retrieve raw search response
        raw_response = search_tool.run(
            search_query=validated_input.search_query
        )

        # Validate response structure
        if not isinstance(raw_response, dict):
            raise ValueError(
                "Unexpected Serper response type."
            )

        news_articles = raw_response.get("news")

        if not isinstance(news_articles, list):
            raise ValueError(
                "Invalid news response structure."
            )

        # Initialize cleaned article list
        cleaned_articles = []

        # Extract required fields
        for article in news_articles:

            cleaned_article = {
                "title": article.get("title", ""),
                "link": article.get("link", ""),
                "snippet": article.get("snippet", ""),
                "date": article.get("date", ""),
                "source": article.get("source", "")
            }

            cleaned_articles.append(cleaned_article)

        # Return optimized JSON response
        return json.dumps(
            cleaned_articles,
            ensure_ascii=False,
            separators=(",", ":")
        )
        
# Initialize custom search tool
optimized_search_tool = OptimizedNewsSearchTool()

print("\n===== CUSTOM TOOL INITIALIZATION =====")
print("Tool Name:", optimized_search_tool.name)
print("Tool Description:", optimized_search_tool.description)
print("Tool Created Successfully.")

print("\n===== CUSTOM TOOL EXECUTION TEST =====")

# Execute the custom tool
optimized_response = optimized_search_tool.run(
    search_query="Latest technology news today"
)

# Inspect the response
print("Response Data Type:", type(optimized_response))

# Convert JSON string into Python list
optimized_articles = json.loads(optimized_response)

print("Total Articles:", len(optimized_articles))

# Display first article
if optimized_articles:
    print("\nFirst Optimized Article:")
    print(
        json.dumps(
            optimized_articles[0],
            indent=4,
            ensure_ascii=False
        )
    )

# Measure optimized response
optimized_size = len(optimized_response.encode("utf-8"))
optimized_tokens = len(
    encoding.encode_ordinary(optimized_response)
)

print("\n===== CUSTOM TOOL METRICS =====")
print(f"Payload Size: {optimized_size:,} bytes")
print(f"Token Count: {optimized_tokens:,}")

print("\n===== CUSTOM TOOL OUTPUT VALIDATION =====")

required_fields = {
    "title",
    "link",
    "snippet",
    "date",
    "source"
}

# Validate response type
is_valid_list = isinstance(optimized_articles, list)

# Validate article availability
has_articles = is_valid_list and len(optimized_articles) > 0

# Validate exact fields in every article
fields_valid = has_articles and all(
    isinstance(article, dict)
    and set(article.keys()) == required_fields
    for article in optimized_articles
)

# Validate imageUrl removal
image_removed = has_articles and all(
    isinstance(article, dict)
    and "imageUrl" not in article
    for article in optimized_articles
)

# Overall validation
is_valid = (
    is_valid_list
    and has_articles
    and fields_valid
    and image_removed
)

print("List Structure Valid:", is_valid_list)
print("Articles Available:", has_articles)
print("Required Fields Valid:", fields_valid)
print("Image Data Removed:", image_removed)

print(
    "Overall Validation:",
    "PASSED" if is_valid else "FAILED"
)