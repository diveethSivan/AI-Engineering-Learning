from pydantic import ValidationError

from research_schema import (
    NewsCategory,
    NewsEventType,
    ResearchStatus,
    NewsStory,
    ResearchOutput
)

print("Required libraries imported successfully.")
print("Pydantic models imported successfully.")


# ============================================================
# 6. PREPARE SAMPLE NEWS DATA
# ============================================================

# These are fictional articles used only for schema testing.

sample_story_1 = {
    "headline": "Example company announces a new AI model",
    "summary": "The company announced a new artificial intelligence model.",
    "publisher": "Example Technology News",
    "publication_date": "2027-01-02",
    "reported_recency": "30 minutes ago",
    "url": "https://example.com/new-ai-model",
    "significance": "Introduces new artificial intelligence capabilities.",
    "category": "artificial_intelligence",
    "event_type": "announcement"
}

sample_story_2 = {
    "headline": "Example software company releases security patch",
    "summary": "The company released a patch addressing a security vulnerability.",
    "publisher": "Example Cybersecurity News",
    "publication_date": "2027-01-02",
    "reported_recency": "15 minutes ago",
    "url": "https://example.com/security-patch",
    "significance": "Helps organizations protect their software systems.",
    "category": "cybersecurity",
    "event_type": "confirmed_event"
}

sample_story_3 = {
    "headline": "Example analysts predict growth in semiconductor demand",
    "summary": "Analysts predict semiconductor demand could increase.",
    "publisher": "Example Hardware News",
    "publication_date": None,
    "reported_recency": "10 minutes ago",
    "url": "https://example.com/semiconductor-outlook",
    "significance": "Provides insights into potential hardware industry trends.",
    "category": "hardware",
    "event_type": "prediction"
}


# ============================================================
# 7. DEFINE REUSABLE TEST FUNCTION
# ============================================================

test_results = []


def run_test(test_name, model, input_data, expected_valid):

    print(f"\n===== {test_name} =====")

    try:

        validated_data = model.model_validate(input_data)

        actual_valid = True

        print("Schema Validation: SUCCESS")

        print("\nValidated JSON Output:")

        print(
            validated_data.model_dump_json(
                indent=4
            )
        )

    except ValidationError as error:

        actual_valid = False

        print("Schema Validation: REJECTED")

        for validation_error in error.errors():

            field_name = ".".join(
                str(location)
                for location in validation_error["loc"]
            )

            print(
                "Field:",
                field_name or "Model-level validation"
            )

            print(
                "Error:",
                validation_error["msg"]
            )

    test_passed = actual_valid == expected_valid

    test_results.append({
        "test_name": test_name,
        "passed": test_passed
    })

    print(
        "\nTest Result:",
        "PASSED" if test_passed else "FAILED"
    )


# ============================================================
# 8. TEST VALID INDIVIDUAL NEWS STORY
# ============================================================

run_test(
    test_name="TEST 1 - VALID NEWS STORY",
    model=NewsStory,
    input_data=sample_story_1,
    expected_valid=True
)


# ============================================================
# 9. TEST COMPLETE RESEARCH OUTPUT
# ============================================================

complete_research = {
    "research_date": "2027-01-02",
    "research_status": "complete",
    "stories": [
        sample_story_1,
        sample_story_2,
        sample_story_3
    ],
    "research_notes": "Three candidate news stories identified."
}

run_test(
    test_name="TEST 2 - COMPLETE RESEARCH",
    model=ResearchOutput,
    input_data=complete_research,
    expected_valid=True
)


# ============================================================
# 10. TEST INSUFFICIENT RESEARCH
# ============================================================

insufficient_research = {
    "research_date": "2027-01-02",
    "research_status": "insufficient",
    "stories": [
        sample_story_1,
        sample_story_2
    ],
    "research_notes": "Only two suitable stories were identified."
}

run_test(
    test_name="TEST 3 - INSUFFICIENT RESEARCH",
    model=ResearchOutput,
    input_data=insufficient_research,
    expected_valid=True
)


# ============================================================
# 11. TEST EMPTY RESEARCH RESULTS
# ============================================================

empty_research = {
    "research_date": "2027-01-02",
    "research_status": "insufficient",
    "stories": [],
    "research_notes": "No suitable news stories were identified."
}

run_test(
    test_name="TEST 4 - EMPTY RESEARCH",
    model=ResearchOutput,
    input_data=empty_research,
    expected_valid=True
)


# ============================================================
# 12. TEST INVALID ARTICLE URL
# ============================================================

invalid_url_story = {
    **sample_story_1,
    "url": "invalid-url"
}

run_test(
    test_name="TEST 5 - INVALID URL",
    model=NewsStory,
    input_data=invalid_url_story,
    expected_valid=False
)


# ============================================================
# 13. TEST INVALID TECHNOLOGY CATEGORY
# ============================================================

invalid_category_story = {
    **sample_story_1,
    "category": "sports"
}

run_test(
    test_name="TEST 6 - INVALID CATEGORY",
    model=NewsStory,
    input_data=invalid_category_story,
    expected_valid=False
)


# ============================================================
# 14. TEST INVALID EVENT TYPE
# ============================================================

invalid_event_story = {
    **sample_story_1,
    "event_type": "random_event"
}

run_test(
    test_name="TEST 7 - INVALID EVENT TYPE",
    model=NewsStory,
    input_data=invalid_event_story,
    expected_valid=False
)


# ============================================================
# 15. TEST MISSING MANDATORY FIELD
# ============================================================

missing_field_story = sample_story_1.copy()

missing_field_story.pop("headline")

run_test(
    test_name="TEST 8 - MISSING HEADLINE",
    model=NewsStory,
    input_data=missing_field_story,
    expected_valid=False
)


# ============================================================
# 16. TEST WHITESPACE-ONLY HEADLINE
# ============================================================

empty_headline_story = {
    **sample_story_1,
    "headline": "   "
}

run_test(
    test_name="TEST 9 - WHITESPACE HEADLINE",
    model=NewsStory,
    input_data=empty_headline_story,
    expected_valid=False
)


# ============================================================
# 17. TEST INVALID PUBLICATION DATE
# ============================================================

invalid_date_story = {
    **sample_story_1,
    "publication_date": "invalid-date"
}

run_test(
    test_name="TEST 10 - INVALID PUBLICATION DATE",
    model=NewsStory,
    input_data=invalid_date_story,
    expected_valid=False
)


# ============================================================
# 18. TEST UNKNOWN PUBLICATION DATE
# ============================================================

unknown_date_story = {
    **sample_story_1,
    "publication_date": None
}

run_test(
    test_name="TEST 11 - UNKNOWN PUBLICATION DATE",
    model=NewsStory,
    input_data=unknown_date_story,
    expected_valid=True
)


# ============================================================
# 19. TEST MORE THAN THREE STORIES
# ============================================================

too_many_stories = {
    **complete_research,
    "stories": [
        sample_story_1,
        sample_story_2,
        sample_story_3,
        sample_story_1
    ]
}

run_test(
    test_name="TEST 12 - MORE THAN THREE STORIES",
    model=ResearchOutput,
    input_data=too_many_stories,
    expected_valid=False
)


# ============================================================
# 20. TEST COMPLETE STATUS WITH ONLY TWO STORIES
# ============================================================

incorrect_complete_status = {
    **insufficient_research,
    "research_status": "complete"
}

run_test(
    test_name="TEST 13 - INCORRECT COMPLETE STATUS",
    model=ResearchOutput,
    input_data=incorrect_complete_status,
    expected_valid=False
)


# ============================================================
# 21. TEST INSUFFICIENT STATUS WITH THREE STORIES
# ============================================================

incorrect_insufficient_status = {
    **complete_research,
    "research_status": "insufficient"
}

run_test(
    test_name="TEST 14 - INCORRECT INSUFFICIENT STATUS",
    model=ResearchOutput,
    input_data=incorrect_insufficient_status,
    expected_valid=False
)


# ============================================================
# 22. TEST UNEXPECTED FIELD
# ============================================================

unexpected_field_story = {
    **sample_story_1,
    "imageUrl": "unnecessary-image-data"
}

run_test(
    test_name="TEST 15 - UNEXPECTED FIELD",
    model=NewsStory,
    input_data=unexpected_field_story,
    expected_valid=False
)


# ============================================================
# 23. TEST NESTED MODEL VALIDATION
# ============================================================

invalid_nested_research = {
    **complete_research,
    "stories": [
        sample_story_1,
        invalid_url_story,
        sample_story_3
    ]
}

run_test(
    test_name="TEST 16 - INVALID NESTED NEWS STORY",
    model=ResearchOutput,
    input_data=invalid_nested_research,
    expected_valid=False
)


# ============================================================
# 24. DISPLAY FINAL TEST SUMMARY
# ============================================================

total_tests = len(test_results)

passed_tests = sum(
    1 for result in test_results
    if result["passed"]
)

failed_tests = total_tests - passed_tests

success_percentage = (
    passed_tests / total_tests
) * 100 if total_tests > 0 else 0

print("\n" + "=" * 65)
print("FINAL PYDANTIC SCHEMA TEST SUMMARY")
print("=" * 65)

for result in test_results:

    status = "PASSED" if result["passed"] else "FAILED"

    print(f"{result['test_name']}: {status}")

print("-" * 65)

print("Total Tests:", total_tests)
print("Passed Tests:", passed_tests)
print("Failed Tests:", failed_tests)
print(f"Test Success Rate: {success_percentage:.2f}%")

print(
    "Overall Validation:",
    "PASSED" if failed_tests == 0 else "FAILED"
)

print("=" * 65)