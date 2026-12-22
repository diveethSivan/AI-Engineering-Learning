import json

from pathlib import Path
from collections import Counter
from copy import deepcopy

from knowledge_validator import validate_evidence


DATA_DIR = Path(__file__).resolve().parent / "data"

INPUT_FILE = DATA_DIR / "knowledge_resolved.json"
OUTPUT_FILE = DATA_DIR / "knowledge_validated.json"
REJECTED_FILE = DATA_DIR / "knowledge_validation_rejected.json"


ALLOWED_MAPPINGS = {
    "LISTED_UNDER": {"Department"},
    "TARGETS": {"Beneficiary"},
    "HAS_BENEFIT": {"BenefitType"},
    "APPLIES_TO": {"Crop"},
    "AVAILABLE_IN": {"District", "State"},
    "APPLY_TO": {"Authority"},
    "SUPPORTS": {"Sector"}
}


STRUCTURED_FIELDS = {
    "LISTED_UNDER": "department",
    "TARGETS": "beneficiaries",
    "HAS_BENEFIT": "benefit_type"
}


def validate_relationship(relationship, knowledge):

    relationship_type = relationship.get(
        "relationship_type"
    )

    target_label = relationship.get("target_label")

    if relationship_type not in ALLOWED_MAPPINGS:

        return False, "invalid_relationship_type"

    if target_label not in ALLOWED_MAPPINGS[
        relationship_type
    ]:

        return False, "invalid_target_label"

    for field in ["target_name", "target_id"]:

        value = relationship.get(field)

        if not isinstance(value, str) or not value.strip():

            return False, f"invalid_{field}"

    properties = knowledge["scheme_properties"]

    method = relationship.get("extraction_method")

    if method == "deterministic":

        expected_field = STRUCTURED_FIELDS.get(
            relationship_type
        )

        if not expected_field:

            return False, "invalid_deterministic_mapping"

        if relationship.get("source_field") != expected_field:

            return False, "incorrect_structured_source"

        if (
            relationship.get("original_target_name")
            != properties.get(expected_field)
        ):

            return False, "structured_value_mismatch"

        valid, reason = validate_evidence(
            relationship,
            properties
        )

        return valid, reason

    if method != "llm":

        return False, "unknown_extraction_method"

    if relationship_type in STRUCTURED_FIELDS:

        return False, "unexpected_semantic_mapping"

    evidence_ids = relationship.get("evidence_ids", [])

    evidence_records = relationship.get(
        "evidence_records",
        []
    )

    if not evidence_ids or not evidence_records:

        return False, "missing_evidence_references"

    if len(evidence_ids) != len(evidence_records):

        return False, "evidence_count_mismatch"

    segments = knowledge.get("evidence_segments", {})

    for evidence_id, evidence_record in zip(
        evidence_ids,
        evidence_records
    ):

        segment = segments.get(evidence_id)

        if not segment:

            return False, "unknown_evidence_reference"

        if evidence_record.get("evidence_id") != evidence_id:

            return False, "evidence_id_mismatch"

        if (
            evidence_record.get("source_field")
            != segment["source_field"]
        ):

            return False, "evidence_field_mismatch"

        if (
            evidence_record.get("evidence")
            != segment["text"]
        ):

            return False, "evidence_text_mismatch"

        valid, reason = validate_evidence(
            evidence_record,
            properties
        )

        if not valid:

            return False, reason

    return True, None


def relationship_identity(relationship):

    return (
        relationship["relationship_type"],
        relationship["target_label"],
        relationship["target_id"]
    )


def run_validation():

    with INPUT_FILE.open("r", encoding="utf-8") as file:

        knowledge_records = json.load(file)

    accepted_records = []
    rejected_records = []

    statistics = Counter()

    for knowledge in knowledge_records:

        accepted = []
        rejected = []

        seen = set()

        for relationship in knowledge["relationships"]:

            result = deepcopy(relationship)

            valid, reason = validate_relationship(
                result,
                knowledge
            )

            if not valid:

                result["validation_status"] = "rejected"
                result["rejection_reason"] = reason

                rejected.append(result)

                statistics["rejected"] += 1

                continue

            identity = relationship_identity(result)

            if identity in seen:

                result["validation_status"] = "duplicate"
                result["rejection_reason"] = (
                    "duplicate_relationship"
                )

                rejected.append(result)

                statistics["duplicates"] += 1

                continue

            seen.add(identity)

            result["validation_status"] = (
                "structurally_validated"
            )

            if result["extraction_method"] == "deterministic":

                result["semantic_validation_status"] = (
                    "source_field_verified"
                )

                statistics["deterministic_accepted"] += 1

            else:

                result["semantic_validation_status"] = (
                    "pending_review"
                )

                statistics["semantic_candidates"] += 1

            accepted.append(result)

        accepted_records.append({
            **knowledge,
            "relationships": accepted
        })

        if rejected:

            rejected_records.append({
                "scheme_id": knowledge["scheme_id"],
                "scheme_name": knowledge["scheme_name"],
                "relationships": rejected
            })

    with OUTPUT_FILE.open("w", encoding="utf-8") as file:

        json.dump(
            accepted_records,
            file,
            indent=4,
            ensure_ascii=False
        )

    with REJECTED_FILE.open("w", encoding="utf-8") as file:

        json.dump(
            rejected_records,
            file,
            indent=4,
            ensure_ascii=False
        )

    print("\n========== KNOWLEDGE VALIDATION ==========")

    print(f"Schemes: {len(accepted_records)}")

    for name in [
        "deterministic_accepted",
        "semantic_candidates",
        "rejected",
        "duplicates"
    ]:

        print(f"{name}: {statistics[name]}")

    print(f"Validated knowledge: {OUTPUT_FILE}")
    print(f"Rejected knowledge: {REJECTED_FILE}")

    return accepted_records


if __name__ == "__main__":
    run_validation()