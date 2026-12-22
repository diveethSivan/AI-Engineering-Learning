import json
import time
import hashlib

from pathlib import Path
from openai import AuthenticationError, RateLimitError

from semantic_extractor_v2 import (
    MODEL,
    EXTRACTION_PROMPT,
    create_client,
    extract_semantic_relationships,
    resolve_evidence
)

from extraction_schema_v2 import SemanticExtractionV2
from evidence_segmenter import create_evidence_segments


DATA_DIR = Path(__file__).resolve().parent / "data"

INPUT_FILE = DATA_DIR / "knowledge_deterministic.json"
SAMPLE_FILE = DATA_DIR / "knowledge_hybrid_v2_sample.json"
CHECKPOINT_FILE = DATA_DIR / "extraction_checkpoint.json"
OUTPUT_FILE = DATA_DIR / "knowledge_hybrid_full.json"
ERROR_FILE = DATA_DIR / "batch_extraction_errors.json"

REQUEST_DELAY = 1


def load_json(path, default=None):

    if not path.exists():
        return default

    with path.open("r", encoding="utf-8") as file:
        return json.load(file)


def save_json(path, data):

    temporary_file = path.with_suffix(".tmp")

    with temporary_file.open("w", encoding="utf-8") as file:

        json.dump(
            data,
            file,
            indent=4,
            ensure_ascii=False
        )

    temporary_file.replace(path)


def create_fingerprint(knowledge, segments):

    payload = {
        "knowledge": knowledge,
        "segments": segments,
        "model": MODEL,
        "prompt": EXTRACTION_PROMPT,
        "schema": SemanticExtractionV2.model_json_schema(),
        "pipeline_version": "2.1"
    }

    serialized = json.dumps(
        payload,
        sort_keys=True,
        ensure_ascii=False
    )

    return hashlib.sha256(
        serialized.encode("utf-8")
    ).hexdigest()


def process_scheme(client, knowledge, segments):

    candidates, usage = extract_semantic_relationships(
        client,
        segments
    )

    passed = []
    rejected = []

    for candidate in candidates:

        relationship, valid = resolve_evidence(
            candidate,
            segments,
            knowledge["scheme_properties"]
        )

        if valid:
            passed.append(relationship)
        else:
            rejected.append(relationship)

    return {
        **knowledge,
        "evidence_segments": segments,
        "relationships": knowledge["relationships"] + passed,
        "rejected_relationships": rejected,
        "token_usage": usage
    }


def run_batch():

    records = load_json(INPUT_FILE)

    if not records:
        raise ValueError("No deterministic knowledge found.")

    checkpoint = load_json(CHECKPOINT_FILE, {})
    errors = []

    completed = []
    reused = 0
    processed = 0

    total_input_tokens = 0
    total_output_tokens = 0

    print("\n========== BATCH EXTRACTION ==========")
    print(f"Total schemes: {len(records)}")
    print(f"Model: {MODEL}")

    with create_client() as client:

        for index, knowledge in enumerate(records, start=1):

            scheme_id = knowledge["scheme_id"]
            scheme_name = knowledge["scheme_name"]

            segments = create_evidence_segments(
                knowledge["scheme_properties"]
            )

            fingerprint = create_fingerprint(
                knowledge,
                segments
            )

            cached = checkpoint.get(scheme_id)

            if (
                cached
                and cached["fingerprint"] == fingerprint
            ):

                completed.append(cached["knowledge"])
                reused += 1

                print(
                    f"[{index}/{len(records)}] "
                    f"Checkpoint reused: {scheme_name}"
                )

                continue

            try:

                print(
                    f"[{index}/{len(records)}] "
                    f"Processing: {scheme_name}"
                )

                result = process_scheme(
                    client,
                    knowledge,
                    segments
                )

                checkpoint[scheme_id] = {
                    "fingerprint": fingerprint,
                    "knowledge": result
                }

                save_json(CHECKPOINT_FILE, checkpoint)

                completed.append(result)

                processed += 1

                usage = result["token_usage"]

                total_input_tokens += usage["input_tokens"]
                total_output_tokens += usage["output_tokens"]

                print(
                    f"  Relationships: "
                    f"{len(result['relationships'])}"
                )

                print(
                    f"  Rejected references: "
                    f"{len(result['rejected_relationships'])}"
                )

                time.sleep(REQUEST_DELAY)

            except Exception as error:

                errors.append({
                    "scheme_id": scheme_id,
                    "scheme_name": scheme_name,
                    "error_type": type(error).__name__,
                    "error": str(error)
                })

                save_json(ERROR_FILE, errors)

                print(f"  Failed: {error}")

                if isinstance(
                    error,
                    (AuthenticationError, RateLimitError)
                ):
                    print("Stopping batch due to API error.")
                    break

    save_json(OUTPUT_FILE, completed)
    save_json(ERROR_FILE, errors)

    print("\n========== BATCH SUMMARY ==========")

    print(f"Total schemes: {len(records)}")
    print(f"Newly processed: {processed}")
    print(f"Checkpoint reused: {reused}")
    print(f"Completed: {len(completed)}")
    print(f"Failed: {len(errors)}")
    print(f"Remaining: {len(records) - len(completed)}")

    print(f"New input tokens: {total_input_tokens}")
    print(f"New output tokens: {total_output_tokens}")

    print(f"Output: {OUTPUT_FILE}")

    if len(completed) != len(records):

        raise RuntimeError(
            "Batch incomplete. Rerun to resume extraction."
        )

    return completed


if __name__ == "__main__":
    run_batch()