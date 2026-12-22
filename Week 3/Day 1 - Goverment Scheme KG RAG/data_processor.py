import json
import re

from pathlib import Path
from urllib.parse import urlparse, parse_qs
from datetime import datetime


DATA_DIR = Path(__file__).resolve().parent / "data"

INPUT_FILE = DATA_DIR / "schemes_raw.json"
OUTPUT_FILE = DATA_DIR / "schemes_normalized.json"
ERROR_FILE = DATA_DIR / "validation_errors.json"


FIELD_MAPPING = {
    "source_url": "source_url",
    "Concerned Department": "department",
    "Concerned District": "district",
    "Organisation Name": "organisation_name",
    "Scheme Details": "scheme_details",
    "Scheme Title/Name": "scheme_name",
    "Associated Scheme": "associated_scheme",
    "Sponsered By": "sponsored_by",
    "Funding Pattern": "funding_pattern",
    "Beneficiaries": "beneficiaries",
    "Types of Benefits": "benefit_type",
    "Income": "income",
    "Age From": "age_from",
    "Age To": "age_to",
    "Community": "community",
    "How To avail": "application_process",
    "Introduced On": "introduced_on",
    "Description": "description",
    "Scheme Type": "scheme_type",
    "Uploaded File": "uploaded_file",
    "scraped_at": "scraped_at"
}


def load_json(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


def save_json(data, file_path):
    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(
            data,
            file,
            indent=4,
            ensure_ascii=False
        )


def clean_value(value):

    if value is None:
        return None

    if not isinstance(value, str):
        return value

    value = value.strip()

    if value.casefold() in {"", "-", "na", "n/a", "null"}:
        return None

    value = value.replace("\r\n", "\n")
    value = value.replace("\r", "\n")

    paragraphs = re.split(r"\n\s*\n", value)

    cleaned_paragraphs = [
        " ".join(paragraph.split())
        for paragraph in paragraphs
        if paragraph.strip()
    ]

    return "\n\n".join(cleaned_paragraphs)


def extract_scheme_id(source_url):

    if not source_url:
        raise ValueError("Source URL is missing")

    parsed_url = urlparse(source_url)

    if (
        parsed_url.scheme != "https"
        or parsed_url.hostname not in {
            "www.tn.gov.in",
            "tn.gov.in"
        }
        or parsed_url.path != "/scheme_details.php"
    ):
        raise ValueError("Invalid scheme source URL")

    query_params = parse_qs(parsed_url.query)

    scheme_ids = query_params.get("id", [])

    if len(scheme_ids) != 1:
        raise ValueError("Invalid or missing scheme ID")

    return f"TN_{scheme_ids[0]}"


def normalize_date(value):

    if value is None:
        return None

    try:
        return datetime.fromisoformat(value).date().isoformat()

    except ValueError:
        return value


def identify_quality_flags(scheme):

    flags = []

    if scheme["district"] is None:
        flags.append("district_not_structured")

    if scheme["funding_pattern"] is None:
        flags.append("funding_not_specified")

    if scheme["application_process"] is None:
        flags.append("application_process_not_specified")

    if scheme["introduced_on"] is None:
        flags.append("introduction_date_unknown")

    if (
        scheme["scheme_type"] == "Download"
        and scheme["uploaded_file"] is None
    ):
        flags.append("attachment_requires_verification")

    flags.append("department_classification_unverified")
    flags.append("current_scheme_status_unverified")

    return flags


def normalize_scheme(raw_scheme):

    normalized = {}

    for raw_field, standard_field in FIELD_MAPPING.items():

        normalized[standard_field] = clean_value(
            raw_scheme.get(raw_field)
        )

    normalized["scheme_id"] = extract_scheme_id(
        normalized["source_url"]
    )

    normalized["introduced_on"] = normalize_date(
        normalized["introduced_on"]
    )

    normalized["quality_flags"] = identify_quality_flags(
        normalized
    )

    return normalized


def validate_scheme(scheme):

    required_fields = [
        "scheme_id",
        "scheme_name",
        "source_url",
        "department",
        "description"
    ]

    errors = []

    for field in required_fields:

        if not scheme.get(field):
            errors.append(f"Missing required field: {field}")

    return errors


def process_schemes(raw_schemes):

    normalized_schemes = []
    validation_errors = []

    seen_ids = set()

    for raw_scheme in raw_schemes:

        try:
            scheme = normalize_scheme(raw_scheme)

            errors = validate_scheme(scheme)

            scheme_id = scheme["scheme_id"]

            if scheme_id in seen_ids:
                errors.append("Duplicate scheme ID")

            if errors:
                raise ValueError("; ".join(errors))

            seen_ids.add(scheme_id)

            normalized_schemes.append(scheme)

        except (ValueError, TypeError) as error:

            validation_errors.append({
                "scheme_name": raw_scheme.get(
                    "Scheme Title/Name"
                ),
                "source_url": raw_scheme.get(
                    "source_url"
                ),
                "error": str(error)
            })

    return normalized_schemes, validation_errors


def main():

    raw_schemes = load_json(INPUT_FILE)

    normalized, errors = process_schemes(raw_schemes)

    save_json(normalized, OUTPUT_FILE)
    save_json(errors, ERROR_FILE)

    print("\n========== DATA PROCESSING SUMMARY ==========")

    print("Input Records:", len(raw_schemes))
    print("Normalized Records:", len(normalized))
    print("Validation Errors:", len(errors))

    if normalized:

        print("\n========== SAMPLE NORMALIZED SCHEME ==========\n")

        print(json.dumps(
            normalized[0],
            indent=4,
            ensure_ascii=False
        ))

    print("\nNormalized data saved to:", OUTPUT_FILE)
    print("Validation errors saved to:", ERROR_FILE)


if __name__ == "__main__":
    main()