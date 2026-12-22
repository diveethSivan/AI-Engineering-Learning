import re

from typing import Literal

from pydantic import (
    BaseModel,
    ConfigDict,
    field_validator,
    model_validator
)


class ExtractedRelationshipV2(BaseModel):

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

    evidence_ids: list[str]

    context: str | None

    @field_validator("target_name")
    @classmethod
    def validate_target_name(cls, value):

        value = value.strip()

        if not value:
            raise ValueError("Target name cannot be empty.")

        return value

    @field_validator("evidence_ids")
    @classmethod
    def validate_evidence_ids(cls, values):

        if not values:
            raise ValueError("Evidence IDs are required.")

        cleaned_ids = []

        for evidence_id in values:

            evidence_id = evidence_id.strip()

            if not re.fullmatch(r"[NDAF]\d{3,}", evidence_id):

                raise ValueError(
                    f"Invalid evidence ID: {evidence_id}"
                )

            if evidence_id not in cleaned_ids:
                cleaned_ids.append(evidence_id)

        return cleaned_ids

    @model_validator(mode="after")
    def validate_relationship_mapping(self):

        allowed_mappings = {
            "APPLIES_TO": {"Crop"},
            "AVAILABLE_IN": {"District", "State"},
            "APPLY_TO": {"Authority"},
            "SUPPORTS": {"Sector"}
        }

        if self.target_label not in allowed_mappings[
            self.relationship_type
        ]:

            raise ValueError(
                f"Invalid mapping: "
                f"{self.relationship_type} -> "
                f"{self.target_label}"
            )

        return self


class SemanticExtractionV2(BaseModel):

    model_config = ConfigDict(extra="forbid")

    relationships: list[ExtractedRelationshipV2]