import json

from pathlib import Path


DATA_DIR = Path(__file__).resolve().parent / "data"

INPUT_FILE = DATA_DIR / "schemes_normalized.json"

OUTPUT_FILE = DATA_DIR / "knowledge_deterministic.json"


STRUCTURED_MAPPINGS = {
    "department": {
        "relationship_type": "LISTED_UNDER",
        "target_label": "Department"
    },
    "beneficiaries": {
        "relationship_type": "TARGETS",
        "target_label": "Beneficiary"
    },
    "benefit_type": {
        "relationship_type": "HAS_BENEFIT",
        "target_label": "BenefitType"
    }
}


def load_schemes():

    with INPUT_FILE.open(
        "r",
        encoding="utf-8"
    ) as file:

        return json.load(file)


def extract_deterministic_relationships(scheme):

    relationships = []

    for source_field, mapping in STRUCTURED_MAPPINGS.items():

        value = scheme.get(source_field)

        if not isinstance(value, str) or not value.strip():
            continue

        relationship = {
            "relationship_type": mapping["relationship_type"],
            "target_label": mapping["target_label"],
            "target_name": value.strip(),
            "source_field": source_field,
            "evidence": value,
            "context": None,
            "extraction_method": "deterministic",
            "validation_status": "pending_validation"
        }

        relationships.append(relationship)

    return relationships


def extract_scheme_knowledge(scheme):

    return {
        "scheme_id": scheme["scheme_id"],
        "scheme_name": scheme["scheme_name"],
        "source_url": scheme["source_url"],
        "scheme_properties": scheme.copy(),
        "relationships": (
            extract_deterministic_relationships(scheme)
        )
    }


def save_knowledge(knowledge):

    with OUTPUT_FILE.open(
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            knowledge,
            file,
            indent=4,
            ensure_ascii=False
        )


def main():

    schemes = load_schemes()

    extracted_knowledge = []

    for scheme in schemes:

        knowledge = extract_scheme_knowledge(scheme)

        extracted_knowledge.append(knowledge)

    save_knowledge(extracted_knowledge)

    total_relationships = sum(
        len(item["relationships"])
        for item in extracted_knowledge
    )

    print("========== EXTRACTION SUMMARY ==========")

    print(f"Total schemes: {len(schemes)}")

    print(
        f"Successfully extracted: "
        f"{len(extracted_knowledge)}"
    )

    print(
        f"Deterministic relationships: "
        f"{total_relationships}"
    )

    print(f"Output file: {OUTPUT_FILE}")

    if extracted_knowledge:

        print("\n========== SAMPLE KNOWLEDGE ==========\n")

        print(
            json.dumps(
                extracted_knowledge[0],
                indent=4,
                ensure_ascii=False
            )
        )


if __name__ == "__main__":
    main()