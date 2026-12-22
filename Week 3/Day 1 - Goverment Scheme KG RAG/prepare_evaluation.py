import json
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent / "data"


def normalize(text):
    return " ".join(text.casefold().split())


def main():

    schemes = json.loads(
        (DATA_DIR / "schemes_normalized.json")
        .read_text(encoding="utf-8-sig")
    )

    by_name = {
        normalize(s["scheme_name"]): s
        for s in schemes
    }

    specs = [

        (
            "Q001",
            "What is the subsidy for buying a generator?",
            ["Generator subsidy"],
            "financial_benefit"
        ),

        (
            "Q002",
            "How much assistance is available for "
            "purchasing a generator set?",
            ["Generator subsidy"],
            "semantic_paraphrase"
        ),

        (
            "Q003",
            "What is the application deadline for "
            "the Generator subsidy?",
            ["Generator subsidy"],
            "application_deadline"
        ),

        (
            "Q004",
            "How can I apply for Training to Farmers?",
            ["Training to Farmers"],
            "application_process"
        ),

        (
            "Q005",
            "How much financial assistance is provided "
            "under Training to Farmers?",
            ["Training to Farmers"],
            "financial_benefit"
        ),

        (
            "Q006",
            "Which scheme directly subsidizes "
            "electricity consumption charges?",
            ["Low Tension power tariff subsidy"],
            "semantic_retrieval"
        ),

        (
            "Q007",
            "What schemes are available for maize "
            "farmers in Coimbatore?",
            [
                "Distribution of Certified Seeds of maize",
                "Organizing Block Demonstration through "
                "Department and also through TNAU",
                "Production of Certified Seeds of Maize",
                "Training to Farmers",
                "Distribution of Minikits at free of cost"
            ],
            "multi_entity"
        ),

        (
            "Q008",
            "What is the financial assistance for "
            "certified maize seed distribution?",
            ["Distribution of Certified Seeds of maize"],
            "financial_benefit"
        ),

        (
            "Q009",
            "What subsidy supports certified maize "
            "seed production?",
            ["Production of Certified Seeds of Maize"],
            "financial_benefit"
        ),

        (
            "Q010",
            "What is the funding pattern for "
            "Distribution of Minikits at free of cost?",
            ["Distribution of Minikits at free of cost"],
            "exact_scheme"
        )
    ]

    cases = []
    unresolved = []

    for case_id, question, names, category in specs:

        missing = [
            name for name in names
            if normalize(name) not in by_name
        ]

        if missing:
            unresolved.append({
                "case_id": case_id,
                "missing_names": missing
            })
            continue

        cases.append({
            "case_id": case_id,
            "question": question,
            "category": category,
            "relevant_scheme_ids": [
                by_name[normalize(name)]["scheme_id"]
                for name in names
            ],
            "expected_scheme_names": names,
            "label_status": "provisional",
            "split": "development"
        })

    for index, scheme in enumerate(schemes, 1):

        cases.append({
            "case_id": f"TITLE_{index:03d}",
            "question": (
                "Explain the funding pattern and benefits "
                "of the " + scheme["scheme_name"] + " scheme."
            ),
            "category": "synthetic_exact_title",
            "relevant_scheme_ids": [scheme["scheme_id"]],
            "expected_scheme_names": [scheme["scheme_name"]],
            "label_status": "provisional",
            "split": "synthetic"
        })

    output = DATA_DIR / "evaluation_dataset.json"

    output.write_text(
        json.dumps(cases, indent=2, ensure_ascii=False),
        encoding="utf-8"
    )

    print(f"Source schemes: {len(schemes)}")
    print(f"Evaluation cases: {len(cases)}")

    print(
        "Development:",
        sum(c["split"] == "development" for c in cases)
    )

    print(
        "Synthetic:",
        sum(c["split"] == "synthetic" for c in cases)
    )

    if unresolved:
        print("Unresolved evaluation cases:")
        print(json.dumps(unresolved, indent=2))

    print("Labels are provisional, not verified ground truth.")


if __name__ == "__main__":
    main()
