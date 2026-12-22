import json

from pathlib import Path


DATA_DIR = Path(__file__).resolve().parent / "data"

INPUT_FILE = DATA_DIR / "schemes_normalized.json"

OUTPUT_FILE = DATA_DIR / "evidence_segments_sample.json"


FIELD_CONFIG = {
    "scheme_name": {
        "prefix": "N",
        "split_paragraphs": False
    },
    "description": {
        "prefix": "D",
        "split_paragraphs": True
    },
    "application_process": {
        "prefix": "A",
        "split_paragraphs": False
    },
    "funding_pattern": {
        "prefix": "F",
        "split_paragraphs": False
    }
}


def create_evidence_segments(scheme):

    segments = {}

    for field_name, config in FIELD_CONFIG.items():

        source_text = scheme.get(field_name)

        if not isinstance(source_text, str):
            continue

        if not source_text.strip():
            continue

        if config["split_paragraphs"]:

            paragraphs = source_text.split("\n\n")

        else:

            paragraphs = [source_text]

        segment_number = 1

        for paragraph in paragraphs:

            text = paragraph.strip()

            if not text:
                continue

            evidence_id = (
                f"{config['prefix']}"
                f"{segment_number:03d}"
            )

            segments[evidence_id] = {
                "source_field": field_name,
                "text": text
            }

            segment_number += 1

    return segments


def main():

    with INPUT_FILE.open(
        "r",
        encoding="utf-8"
    ) as file:

        schemes = json.load(file)

    if not schemes:

        raise ValueError("No schemes available.")

    scheme = schemes[0]

    segments = create_evidence_segments(scheme)

    output = {
        "scheme_id": scheme["scheme_id"],
        "scheme_name": scheme["scheme_name"],
        "evidence_segments": segments
    }

    with OUTPUT_FILE.open(
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            output,
            file,
            indent=4,
            ensure_ascii=False
        )

    print("========== EVIDENCE SEGMENTATION ==========")

    print(f"Scheme: {scheme['scheme_name']}")

    print(f"Total evidence segments: {len(segments)}")

    for evidence_id, segment in segments.items():

        print(f"\nEvidence ID: {evidence_id}")

        print(f"Source field: {segment['source_field']}")

        print(f"Text: {segment['text']}")

    print("\n========== SEGMENTATION COMPLETED ==========")

    print(f"Output file: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()