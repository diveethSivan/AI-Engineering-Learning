from typing import Literal

from pydantic import (
    BaseModel,
    ConfigDict,
    field_validator,
    model_validator,
    ValidationError
)


class ExtractedRelationship(BaseModel):

    model_config = ConfigDict(extra="forbid")

    relationship_type: Literal[
        "APPLIES_TO",
        "AVAILABLE_IN",
        "APPLY_TO",
        "SUPPORTS"
    ]

    target_label: Literal[
        "Crop",
        "District",
        "State",
        "Authority",
        "Sector"
    ]

    target_name: str

    source_field: Literal[
        "description",
        "application_process",
        "funding_pattern",
        "scheme_name"
    ]

    evidence: str

    context: str | None

    @field_validator("target_name", "evidence")
    @classmethod
    def validate_non_empty(cls, value):

        value = value.strip()

        if not value:
            raise ValueError("Value cannot be empty.")

        return value

    @model_validator(mode="after")
    def validate_relationship_mapping(self):

        allowed_mappings = {
            "APPLIES_TO": {"Crop"},
            "AVAILABLE_IN": {"District", "State"},
            "APPLY_TO": {"Authority"},
            "SUPPORTS": {"Sector"}
        }

        allowed_labels = allowed_mappings[
            self.relationship_type
        ]

        if self.target_label not in allowed_labels:
            raise ValueError(
                f"Invalid relationship mapping: "
                f"{self.relationship_type} -> "
                f"{self.target_label}"
            )

        return self


class SemanticExtraction(BaseModel):

    model_config = ConfigDict(extra="forbid")

    relationships: list[ExtractedRelationship]


def main():

    sample_data = {
        "relationships": [
            {
                "relationship_type": "APPLIES_TO",
                "target_label": "Crop",
                "target_name": "Maize",
                "source_field": "description",
                "evidence": (
                    "All maize growing farmers are eligible"
                ),
                "context": (
                    "Eligibility is restricted to "
                    "specified districts."
                )
            }
        ]
    }

    print("========== VALID EXTRACTION ==========\n")

    result = SemanticExtraction.model_validate(
        sample_data
    )

    print(result.model_dump_json(indent=4))

    print("\n========== INVALID EXTRACTION ==========\n")

    invalid_data = {
        "relationships": [
            {
                "relationship_type": "APPLIES_TO",
                "target_label": "District",
                "target_name": "Coimbatore",
                "source_field": "description",
                "evidence": "Coimbatore",
                "context": None
            }
        ]
    }

    try:

        SemanticExtraction.model_validate(
            invalid_data
        )

        raise RuntimeError(
            "Invalid extraction was unexpectedly accepted."
        )

    except ValidationError as error:

        print("Invalid relationship rejected successfully.")
        print(error)

    print("\nExtraction schema testing completed.")


if __name__ == "__main__":
    main()