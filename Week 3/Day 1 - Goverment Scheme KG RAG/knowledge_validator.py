import json

from pathlib import Path
from collections import Counter


DATA_DIR = Path(__file__).resolve().parent / "data"

INPUT_FILE = DATA_DIR / "knowledge_hybrid_sample.json"

PASSED_FILE = DATA_DIR / "knowledge_evidence_passed.json"

REJECTED_FILE = DATA_DIR / "knowledge_evidence_rejected.json"


def load_knowledge():

    with INPUT_FILE.open(
        "r",
        encoding="utf-8"
    ) as file:

        return json.load(file)


def validate_evidence(relationship, scheme_properties):

    source_field = relationship.get("source_field")

    evidence = relationship.get("evidence")

    if not isinstance(source_field, str):

        return False, "invalid_source_field"

    source_text = scheme_properties.get(source_field)

    if not isinstance(source_text, str):

        return False, "source_field_missing"

    if not isinstance(evidence, str) or not evidence.strip():

        return False, "empty_or_invalid_evidence"

    if evidence not in source_text:

        return False, "evidence_not_found_in_source"

    return True, None


def validate_scheme_knowledge(knowledge):

    scheme_properties = knowledge["scheme_properties"]

    passed_relationships = []

    rejected_relationships = []

    for relationship in knowledge["relationships"]:

        is_valid, reason = validate_evidence(
            relationship,
            scheme_properties
        )

        result = relationship.copy()

        if is_valid:

            result["validation_status"] = "evidence_verified"

            passed_relationships.append(result)

        else:

            result["validation_status"] = "evidence_rejected"

            result["rejection_reason"] = reason

            rejected_relationships.append(result)

    passed_knowledge = {
        **knowledge,
        "relationships": passed_relationships
    }

    rejected_knowledge = {
        **knowledge,
        "relationships": rejected_relationships
    }

    return passed_knowledge, rejected_knowledge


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


def main():

    knowledge_records = load_knowledge()

    passed_records = []

    rejected_records = []

    statistics = Counter()

    for knowledge in knowledge_records:

        passed, rejected = validate_scheme_knowledge(
            knowledge
        )

        passed_records.append(passed)

        if rejected["relationships"]:

            rejected_records.append(rejected)

        for relationship in passed["relationships"]:

            method = relationship["extraction_method"]

            statistics[f"{method}_passed"] += 1

        for relationship in rejected["relationships"]:

            method = relationship["extraction_method"]

            statistics[f"{method}_rejected"] += 1

    save_json(PASSED_FILE, passed_records)

    save_json(REJECTED_FILE, rejected_records)

    total_passed = (
        statistics["deterministic_passed"]
        + statistics["llm_passed"]
    )

    total_rejected = (
        statistics["deterministic_rejected"]
        + statistics["llm_rejected"]
    )

    total = total_passed + total_rejected

    print("========== EVIDENCE VALIDATION ==========")

    print(f"Schemes processed: {len(knowledge_records)}")

    print(f"Total relationships: {total}")

    print(f"Evidence passed: {total_passed}")

    print(f"Evidence rejected: {total_rejected}")

    print("\n========== METHOD SUMMARY ==========")

    print(
        f"Deterministic passed: "
        f"{statistics['deterministic_passed']}"
    )

    print(
        f"Deterministic rejected: "
        f"{statistics['deterministic_rejected']}"
    )

    print(
        f"LLM passed: "
        f"{statistics['llm_passed']}"
    )

    print(
        f"LLM rejected: "
        f"{statistics['llm_rejected']}"
    )

    if total:

        pass_rate = total_passed / total * 100

        print(f"\nEvidence match rate: {pass_rate:.2f}%")

    print("\n========== REJECTED RELATIONSHIPS ==========")

    for knowledge in rejected_records:

        print(f"\nScheme: {knowledge['scheme_name']}")

        for relationship in knowledge["relationships"]:

            print(f"\nTarget: {relationship['target_name']}")

            print(f"Reason: {relationship['rejection_reason']}")

            print(f"Evidence: {relationship['evidence']}")

    print("\n========== OUTPUT FILES ==========")

    print(f"Passed: {PASSED_FILE}")

    print(f"Rejected: {REJECTED_FILE}")


if __name__ == "__main__":
    main()