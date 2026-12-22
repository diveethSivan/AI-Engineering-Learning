import re
import json
import hashlib
import unicodedata

from copy import deepcopy
from pathlib import Path


DATA_DIR = Path(__file__).resolve().parent / "data"

INPUT_FILE = DATA_DIR / "knowledge_hybrid_full.json"
OUTPUT_FILE = DATA_DIR / "knowledge_resolved.json"


ENTITY_ALIASES = {

    "District": {
        "trichy": "Tiruchirappalli",
        "tiruchirapalli": "Tiruchirappalli",
        "tiruchirappalli": "Tiruchirappalli",
        "tuticorin": "Thoothukudi",
        "thoothukudi": "Thoothukudi",
        "villupuram": "Viluppuram",
        "viluppuram": "Viluppuram",
        "coimbatore": "Coimbatore",
        "kovai": "Coimbatore",
        "pudukkottai": "Pudukkottai",
        "pudukottai": "Pudukkottai"
    },

    "Crop": {
        "maize": "Maize",
        "paddy": "Paddy",
        "groundnut": "Groundnut",
        "groundnuts": "Groundnut",
        "sugarcane": "Sugarcane"
    },

    "State": {
        "tamil nadu": "Tamil Nadu",
        "tamilnadu": "Tamil Nadu"
    },

    "Beneficiary": {
        "farmer": "Farmers",
        "farmers": "Farmers",
        "manufacturer": "Manufacturers",
        "manufacturers": "Manufacturers"
    },

    "BenefitType": {
        "grant": "Grants",
        "grants": "Grants",
        "subsidy": "Subsidy",
        "subsidies": "Subsidy",
        "incentive": "Incentives",
        "incentives": "Incentives"
    }
}


def normalize_text(value):

    value = unicodedata.normalize("NFKC", value)

    return " ".join(value.split()).casefold()


def canonicalize_name(label, name):

    normalized = normalize_text(name)

    aliases = ENTITY_ALIASES.get(label, {})

    if normalized in aliases:
        return aliases[normalized]

    if label == "Authority":

        normalized = re.sub(
            r"^the\s+",
            "",
            normalized
        )

    return normalized.title()


def create_authority_id(name, department):

    identity = (
        normalize_text(department or "unknown")
        + "|"
        + normalize_text(name)
    )

    return "AUTH_" + hashlib.sha256(
        identity.encode("utf-8")
    ).hexdigest()


def resolve_relationship(relationship, scheme_properties):

    result = deepcopy(relationship)

    label = result["target_label"]

    original_name = result["target_name"]

    canonical_name = canonicalize_name(
        label,
        original_name
    )

    result["original_target_name"] = original_name

    result["target_name"] = canonical_name

    result["entity_resolution_method"] = (
        "canonical_alias_mapping"
        if normalize_text(original_name)
        in ENTITY_ALIASES.get(label, {})
        else "text_normalization"
    )

    if label == "Authority":

        result["target_id"] = create_authority_id(
            canonical_name,
            scheme_properties.get("department")
        )

    else:

        result["target_id"] = canonical_name

    return result


def run_entity_resolution():

    with INPUT_FILE.open("r", encoding="utf-8") as file:
        knowledge_records = json.load(file)

    resolved_records = []

    entity_keys = set()
    relationship_count = 0
    renamed_count = 0

    for knowledge in knowledge_records:

        relationships = []

        for relationship in knowledge["relationships"]:

            resolved = resolve_relationship(
                relationship,
                knowledge["scheme_properties"]
            )

            if (
                resolved["original_target_name"]
                != resolved["target_name"]
            ):
                renamed_count += 1

            entity_keys.add((
                resolved["target_label"],
                resolved["target_id"]
            ))

            relationships.append(resolved)

            relationship_count += 1

        resolved_records.append({
            **knowledge,
            "relationships": relationships
        })

    with OUTPUT_FILE.open("w", encoding="utf-8") as file:

        json.dump(
            resolved_records,
            file,
            indent=4,
            ensure_ascii=False
        )

    print("\n========== ENTITY RESOLUTION ==========")

    print(f"Schemes: {len(resolved_records)}")
    print(f"Relationships resolved: {relationship_count}")
    print(f"Names normalized: {renamed_count}")
    print(f"Unique target entities: {len(entity_keys)}")
    print(f"Output: {OUTPUT_FILE}")

    return resolved_records


if __name__ == "__main__":
    run_entity_resolution()