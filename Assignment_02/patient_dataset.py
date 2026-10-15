"""Load, audit, and clean a synthetic patient dataset."""

import json
from pathlib import Path

import pandas as pd


REQUIRED_COLUMNS = ["patient_id", "age", "heart_rate", "department"]
NUMERIC_RULES = {
    "age": (0, 120),
    "heart_rate": (30, 220),
}
MISSING_MARKERS = ["", "missing", "N/A", "-"]
DEPARTMENT_MAP = {
    "GEN MED": "GENERAL MEDICINE",
    "GENERAL MED": "GENERAL MEDICINE",
    "GENERAL-MED": "GENERAL MEDICINE",
    "CARDIO": "CARDIOLOGY",
}


class PatientDataset:
    """Load, audit, and clean a synthetic patient dataset."""

    def __init__(self, path):
        """Load the CSV and retain the original DataFrame."""
        self.path = Path(path)
        self.raw = pd.read_csv(
            self.path,
            na_values=MISSING_MARKERS,
            keep_default_na=True,
            dtype={"patient_id": "string"},
        )

    def validate_required(self, columns):
        """Raise ValueError if required columns are missing."""
        missing = [column for column in columns if column not in self.raw.columns]
        if missing:
            raise ValueError(f"Missing required columns: {', '.join(missing)}")
        return None

    def audit(self):
        """Return a JSON-safe audit of the original data."""
        self.validate_required(REQUIRED_COLUMNS)

        exact_duplicate_count = int(self.raw.duplicated().sum())
        without_exact_duplicates = self.raw.drop_duplicates().copy()
        patient_ids = without_exact_duplicates["patient_id"].astype("string")
        repeated_id_count = int(patient_ids[patient_ids.notna()].duplicated().sum())

        invalid_value_counts = {}
        nonnumeric_counts = {}
        for column, (minimum, maximum) in NUMERIC_RULES.items():
            original = self.raw[column]
            numeric = pd.to_numeric(original, errors="coerce")
            non_missing = original.notna()
            nonnumeric_counts[column] = int((non_missing & numeric.isna()).sum())
            invalid_mask = numeric.notna() & ((numeric < minimum) | (numeric > maximum))
            invalid_value_counts[column] = int(invalid_mask.sum())

        labels = self.raw["department"].dropna().astype(str).unique().tolist()
        return {
            "row_count": int(len(self.raw)),
            "column_count": int(len(self.raw.columns)),
            "missing_counts": {
                str(column): int(count)
                for column, count in self.raw.isna().sum().items()
            },
            "exact_duplicate_count": exact_duplicate_count,
            "repeated_id_count": repeated_id_count,
            "invalid_value_counts": invalid_value_counts,
            "nonnumeric_counts": nonnumeric_counts,
            "department_labels": [str(label) for label in labels],
        }

    def cleaned(self):
        """Return an independent cleaned DataFrame."""
        self.validate_required(REQUIRED_COLUMNS)
        cleaned_data = self.raw.copy(deep=True)
        cleaned_data = cleaned_data.drop_duplicates().reset_index(drop=True)

        cleaned_data["patient_id"] = (
            cleaned_data["patient_id"].astype("string").str.strip()
        )
        ids = cleaned_data["patient_id"]
        if ids.isna().any() or ids.eq("").any():
            raise ValueError("Patient IDs must not be missing or empty.")
        repeated_ids = ids[ids.duplicated(keep=False)]
        if not repeated_ids.empty:
            duplicate_values = sorted(set(repeated_ids.astype(str).tolist()))
            raise ValueError(
                "Conflicting repeated patient IDs require investigation: "
                + ", ".join(duplicate_values)
            )

        department = cleaned_data["department"].astype("string").str.strip().str.upper()
        department = department.replace("", pd.NA).replace(DEPARTMENT_MAP)
        cleaned_data["department"] = department.fillna("Unknown")

        for column, (minimum, maximum) in NUMERIC_RULES.items():
            numeric = pd.to_numeric(cleaned_data[column], errors="coerce")
            numeric = numeric.mask((numeric < minimum) | (numeric > maximum))
            flag_column = f"{column}_imputed"
            cleaned_data[flag_column] = numeric.isna().astype(bool)

            valid_values = numeric.dropna()
            if valid_values.empty:
                raise ValueError(
                    f"Cannot impute {column}: no valid numeric values are available."
                )
            median_value = valid_values.median()
            cleaned_data[column] = numeric.fillna(median_value)

        return cleaned_data

    def save_audit(self, path):
        """Save the original-data audit as readable UTF-8 JSON."""
        destination = Path(path)
        destination.parent.mkdir(parents=True, exist_ok=True)
        with destination.open("w", encoding="utf-8") as json_file:
            json.dump(self.audit(), json_file, indent=4, ensure_ascii=False)
