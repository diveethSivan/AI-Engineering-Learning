from conversation_manager import (
    detect_local_interaction,
    clean_answer_text,
    prepare_history,
    process_message
)


def main():

    tests = [
        ("Hi", "greeting"),
        ("Hello!", "greeting"),
        ("Vanakkam", "greeting"),
        ("வணக்கம்", "greeting"),
        ("Thank you", "thanks"),
        ("Bye", "farewell"),
        ("What can you do?", "capability"),
        ("Hi, what is the generator subsidy?", None),
        ("How can I apply for it?", None)
    ]

    for question, expected in tests:

        actual = detect_local_interaction(question)

        assert actual == expected, (
            question, expected, actual
        )

    print("Local routing: 9/9 passed")

    answer = (
        "The subsidy is 25%. "
        "(S2_E01, S2_E05, S2_E06) [1]"
    )

    assert clean_answer_text(answer) == (
        "The subsidy is 25%. [1]"
    )

    assert clean_answer_text(
        "Rs.1200 per Quintal. [1] [2]"
    ) == "Rs.1200 per Quintal. [1] [2]"

    print("Evidence formatting: 2/2 passed")

    for language in ["English", "Tamil"]:

        result = process_message(
            "Hi",
            language=language
        )

        assert result["route"] == "greeting"
        assert result["sources"] == []
        assert result["claims"] == []
        assert result["fused_results"] == []

    print("Direct bilingual responses: 2/2 passed")

    history = [
        {
            "role": "user",
            "content": "What is the generator subsidy?"
        },
        {
            "role": "assistant",
            "result": {
                "route": "scheme_query",
                "answer": "Generator subsidy information.",
                "sources": [
                    {"scheme_name": "Generator subsidy"}
                ]
            }
        }
    ]

    prepared = prepare_history(history)

    assert len(prepared) == 2

    assert prepared[1]["schemes"] == [
        "Generator subsidy"
    ]

    print("Conversation memory: 1/1 passed")

    print("")
    print("All 14 local tests passed.")
    print("No live API or database requests required.")


if __name__ == "__main__":
    main()
