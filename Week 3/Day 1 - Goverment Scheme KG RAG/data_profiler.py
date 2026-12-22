import json
from pathlib import Path
from collections import Counter


DATA_DIR = Path(__file__).resolve().parent / "data"

INPUT_FILE = DATA_DIR / "schemes_raw.json"
OUTPUT_FILE = DATA_DIR / "data_profile.json"


def load_data():
    with open(INPUT_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def is_missing(value):
    if value is None:
        return True

    if isinstance(value, str):
        return value.strip().lower() in {
            "", "-", "na", "n/a", "null"
        }

    return False


def normalize_text(value):
    if not isinstance(value, str):
        return ""

    return " ".join(value.split()).casefold()


def profile_data(schemes):
    total = len(schemes)

    all_fields = sorted({
        field
        for scheme in schemes
        for field in scheme
    })

    field_profiles = {}

    for field in all_fields:

        missing = sum(
            is_missing(scheme.get(field))
            for scheme in schemes
        )

        populated = total - missing

        field_profiles[field] = {
            "populated": populated,
            "missing": missing,
            "completeness_percentage": round(
                populated / total * 100, 2
            ) if total else 0
        }

    categorical_fields = [
        "Concerned Department",
        "Beneficiaries",
        "Types of Benefits",
        "Sponsered By",
        "Scheme Type"
    ]

    distributions = {}

    for field in categorical_fields:

        distributions[field] = dict(Counter(
            scheme[field]
            for scheme in schemes
            if not is_missing(scheme.get(field))
        ))

    urls = [
        scheme["source_url"]
        for scheme in schemes
        if not is_missing(scheme.get("source_url"))
    ]

    titles = [
        normalize_text(scheme["Scheme Title/Name"])
        for scheme in schemes
        if not is_missing(scheme.get("Scheme Title/Name"))
    ]

    descriptions = [
        normalize_text(scheme["Description"])
        for scheme in schemes
        if not is_missing(scheme.get("Description"))
    ]

    repeated_descriptions = {
        text: count
        for text, count in Counter(descriptions).items()
        if count > 1
    }

    profile = {
        "total_records": total,
        "total_fields": len(all_fields),
        "unique_urls": len(set(urls)),
        "duplicate_urls": len(urls) - len(set(urls)),
        "unique_titles": len(set(titles)),
        "duplicate_titles": len(titles) - len(set(titles)),
        "unique_descriptions": len(set(descriptions)),
        "field_completeness": field_profiles,
        "categorical_distributions": distributions,
        "repeated_descriptions": repeated_descriptions
    }

    return profile


def save_profile(profile):
    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(
            profile,
            file,
            indent=4,
            ensure_ascii=False
        )


def main():
    schemes = load_data()

    profile = profile_data(schemes)

    save_profile(profile)

    print("\n========== DATA PROFILE ==========")

    print("Total Records:", profile["total_records"])
    print("Total Fields:", profile["total_fields"])
    print("Unique URLs:", profile["unique_urls"])
    print("Duplicate URLs:", profile["duplicate_urls"])
    print("Unique Titles:", profile["unique_titles"])
    print("Duplicate Titles:", profile["duplicate_titles"])
    print("Unique Descriptions:", profile["unique_descriptions"])

    print("\n========== FIELD COMPLETENESS ==========")

    for field, stats in profile["field_completeness"].items():

        print(
            f"{field}: "
            f"{stats['completeness_percentage']}% complete"
        )

    print("\n========== DISTRIBUTIONS ==========")

    for field, distribution in (
        profile["categorical_distributions"].items()
    ):
        print(f"\n{field}:")

        for value, count in distribution.items():
            print(f"  {value}: {count}")

    print("\nProfile saved to:", OUTPUT_FILE)


if __name__ == "__main__":
    main()