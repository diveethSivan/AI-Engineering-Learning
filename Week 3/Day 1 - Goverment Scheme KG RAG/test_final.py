from conversation_manager import (
    resolve_response_language,
    process_message,
    clean_answer_text
)

from futuristic_styles import (
    NEURAL_GRAPH,
    FUTURISTIC_LOADER
)


def main():

    cases = [
        ("Hello", "Auto Detect", "English"),
        ("வணக்கம்", "Auto Detect", "Tamil"),
        (
            "விவசாயிகளுக்கு என்ன மானியங்கள் உள்ளன?",
            "Auto Detect",
            "Tamil"
        ),
        ("வணக்கம்", "English", "English"),
        ("Hello", "Tamil", "Tamil")
    ]

    for question, preference, expected in cases:

        actual = resolve_response_language(
            question, preference
        )

        assert actual == expected, (
            question, expected, actual
        )

    print("Language detection: 5/5 passed")

    result = process_message(
        "வணக்கம்",
        language="Auto Detect"
    )

    assert result["route"] == "greeting"
    assert result["response_language"] == "Tamil"
    assert "வணக்கம்" in result["answer"]
    assert result["sources"] == []

    print("Automatic Tamil greeting: passed")

    result = process_message(
        "Hi",
        language="Auto Detect"
    )

    assert result["response_language"] == "English"
    assert result["route"] == "greeting"

    print("Automatic English greeting: passed")

    assert clean_answer_text(
        "Subsidy is 25%. (S2_E01, S2_E02) [1]"
    ) == "Subsidy is 25%. [1]"

    print("Citation formatting: passed")

    assert "<svg" in NEURAL_GRAPH
    assert "radar-sweep" in FUTURISTIC_LOADER

    print("Animation module imports: passed")
    print("All final local tests passed.")


if __name__ == "__main__":
    main()
