from datetime import date
from enum import Enum
from pydantic import (
    BaseModel,
    Field,
    HttpUrl,
    ConfigDict,
    model_validator
)


# ============================================================
# 1. TECHNOLOGY CATEGORIES
# ============================================================

class NewsCategory(str, Enum):

    ARTIFICIAL_INTELLIGENCE = "artificial_intelligence"
    CYBERSECURITY = "cybersecurity"
    SOFTWARE = "software"
    HARDWARE = "hardware"
    TECHNOLOGY_INDUSTRY = "technology_industry"
    OTHER = "other"


# ============================================================
# 2. NEWS EVENT TYPES
# ============================================================

class NewsEventType(str, Enum):

    CONFIRMED_EVENT = "confirmed_event"
    ANNOUNCEMENT = "announcement"
    PREDICTION = "prediction"
    RUMOUR = "rumour"
    OPINION = "opinion"
    ANALYSIS = "analysis"
    UNKNOWN = "unknown"


# ============================================================
# 3. RESEARCH STATUS
# ============================================================

class ResearchStatus(str, Enum):

    COMPLETE = "complete"
    INSUFFICIENT = "insufficient"


# ============================================================
# 4. INDIVIDUAL NEWS STORY MODEL
# ============================================================

class NewsStory(BaseModel):

    model_config = ConfigDict(
        str_strip_whitespace=True,
        extra="forbid"
    )

    headline: str = Field(
        ...,
        min_length=1,
        description="Original news article headline."
    )

    summary: str = Field(
        ...,
        min_length=1,
        description="Concise factual summary of the news."
    )

    publisher: str = Field(
        ...,
        min_length=1,
        description="Name of the news publisher."
    )

    publication_date: date | None = Field(
        default=None,
        description=(
            "Actual publication date when supported by evidence. "
            "Return null if the date cannot be determined reliably."
        )
    )

    reported_recency: str = Field(
        ...,
        min_length=1,
        description="Original publication recency reported by Serper."
    )

    url: HttpUrl = Field(
        ...,
        description="Direct URL of the original news article."
    )

    significance: str = Field(
        ...,
        min_length=1,
        description="Explanation of why the news is significant."
    )

    category: NewsCategory = Field(
        ...,
        description="Technology category of the news article."
    )

    event_type: NewsEventType = Field(
        ...,
        description=(
            "Nature of the news, such as a confirmed event, "
            "announcement, prediction, rumour or opinion."
        )
    )


# ============================================================
# 5. PARENT RESEARCH OUTPUT MODEL
# ============================================================

class ResearchOutput(BaseModel):

    model_config = ConfigDict(
        str_strip_whitespace=True,
        extra="forbid"
    )

    research_date: date = Field(
        ...,
        description="Target date of the technology newsletter."
    )

    research_status: ResearchStatus = Field(
        ...,
        description="Whether the research is complete or insufficient."
    )

    stories: list[NewsStory] = Field(
        ...,
        min_length=0,
        max_length=3,
        description="List of up to three selected news stories."
    )

    research_notes: str = Field(
        ...,
        min_length=1,
        description=(
            "Research observations or reason for insufficient results."
        )
    )

    @model_validator(mode="after")
    def validate_research_status(self):

        story_count = len(self.stories)

        if (
            self.research_status == ResearchStatus.COMPLETE
            and story_count != 3
        ):
            raise ValueError(
                "Complete research must contain exactly three stories."
            )

        if (
            self.research_status == ResearchStatus.INSUFFICIENT
            and story_count >= 3
        ):
            raise ValueError(
                "Insufficient research must contain fewer than three stories."
            )

        return self