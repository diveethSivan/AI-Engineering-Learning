import json

from pathlib import Path
from copy import deepcopy

from knowledge_validator import validate_evidence


DATA_DIR = Path(__file__).resolve().parent / "data"

PASSED_FILE = DATA_DIR / "knowledge_evidence_passed.json"

REJECTED_FILE = DATA_DIR / "knowledge_evidence_rejected.json"

OUTPUT_FILE = DATA_DIR / "knowledge_evidence_recovered.json"

UNRESOLVED_FILE = DATA_DIR / "knowledge_evidence_unresolved.json"


def load_json(file_path):

    with file_path.open(
        "r",
        encoding="utf-8"
    ) as file:

        return json.load(file)


def save_json(file_path, data):

    with file_path.open(
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            data,
            file,
            indent=4,
            ensure_ascii=False
        )


def recover_authority_evidence(
    relationship,
    scheme_properties
):

    if relationship.get("relationship_type") != "APPLY_TO":

        return None

    if relationship.get("target_label") != "Authority":

        return None

    if relationship.get("source_field") != "application_process":

        return None

    if relationship.get("rejection_reason") != "evidence_not_found_in_source":

        return None

    source_text = scheme_properties.get(
        "application_process"
    )

    target_name = relationship.get("target_name")

    if not isinstance(source_text, str):

        return None

    if not isinstance(target_name, str) or not target_name.strip():

        return None

    paragraphs = [
        paragraph.strip()
        for paragraph in source_text.split("\n\n")
        if paragraph.strip()
    ]

    if not paragraphs:

        return None

    expected_heading = (
        "The application is to be submitted to:"
    )

    if paragraphs[0] != expected_heading:

        return None

    if target_name not in paragraphs[1:]:

        return None

    recovered = deepcopy(relationship)

    recovered["original_evidence"] = (
        relationship["evidence"]
    )

    recovered["evidence"] = source_text

    recovered["evidence_recovery_method"] = (
        "deterministic_source_retrieval"
    )

    recovered.pop("rejection_reason", None)

    is_valid, reason = validate_evidence(
        recovered,
        scheme_properties
    )

    if not is_valid:

        return None

    recovered["validation_status"] = "evidence_verified"

    recovered["semantic_validation_status"] = (
        "pending_review"
    )

    return recovered


def main():

    passed_records = load_json(PASSED_FILE)

    rejected_records = load_json(REJECTED_FILE)

    knowledge_index = {
        record["scheme_id"]: deepcopy(record)
        for record in passed_records
    }

    unresolved_records = []

    recovered_count = 0

    unresolved_count = 0

    original_passed_count = sum(
        len(record["relationships"])
        for record in passed_records
    )

    print("========== EVIDENCE RECOVERY ==========")

    for knowledge in rejected_records:

        scheme_id = knowledge["scheme_id"]

        if scheme_id not in knowledge_index:

            raise ValueError(
                f"Unknown scheme ID: {scheme_id}"
            )

        scheme_properties = knowledge_index[
            scheme_id
        ]["scheme_properties"]

        unresolved_relationships = []

        for relationship in knowledge["relationships"]:

            recovered = recover_authority_evidence(
                relationship,
                scheme_properties
            )

            if recovered is not None:

                knowledge_index[scheme_id][
                    "relationships"
                ].append(recovered)

                recovered_count += 1

                print(
                    f"Recovered: "
                    f"{relationship['target_name']}"
                )

            else:

                unresolved_relationships.append(
                    relationship
                )

                unresolved_count += 1

                print(
                    f"Unresolved: "
                    f"{relationship['target_name']}"
                )

        if unresolved_relationships:

            unresolved_records.append({
                **knowledge,
                "relationships": unresolved_relationships
            })

    final_knowledge = list(
        knowledge_index.values()
    )

    save_json(
        OUTPUT_FILE,
        final_knowledge
    )

    save_json(
        UNRESOLVED_FILE,
        unresolved_records
    )

    print("\n========== RECOVERY SUMMARY ==========")

    print(
        f"Originally evidence verified: "
        f"{original_passed_count}"
    )

    print(
        f"Successfully recovered: "
        f"{recovered_count}"
    )

    print(
        f"Unresolved relationships: "
        f"{unresolved_count}"
    )

    print(
        f"Total evidence verified: "
        f"{original_passed_count + recovered_count}"
    )

    print("\n========== OUTPUT FILES ==========")

    print(f"Recovered knowledge: {OUTPUT_FILE}")

    print(f"Unresolved knowledge: {UNRESOLVED_FILE}")


if __name__ == "__main__":
    main()