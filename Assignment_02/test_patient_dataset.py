"""Run assertion-based tests for PatientDataset."""

import json
import tempfile
from pathlib import Path

import pandas as pd

from patient_dataset import PatientDataset, REQUIRED_COLUMNS


def expect_value_error(function):
    """Assert that a callable raises ValueError."""
    try:
        function()
    except ValueError:
        return
    assert False, "Expected ValueError, but no exception was raised."


def main():
    """Execute the required tests using the supplied CSV and temporary cases."""
    project_dir = Path(__file__).resolve().parent
    source_path = project_dir / "data" / "patients_messy.csv"
    dataset = PatientDataset(source_path)

    assert dataset.audit()["row_count"] == 100
    assert dataset.audit()["column_count"] == 4
    assert dataset.audit()["exact_duplicate_count"] == 1
    assert dataset.audit()["repeated_id_count"] == 0

    original_snapshot = dataset.raw.copy(deep=True)
    cleaned = dataset.cleaned()
    assert len(cleaned) == 99
    assert cleaned["age"].between(0, 120).all()
    assert cleaned["heart_rate"].between(30, 220).all()
    assert int(cleaned["age_imputed"].sum()) == 11
    assert int(cleaned["heart_rate_imputed"].sum()) == 9
    assert cleaned.loc[cleaned["age_imputed"], "age"].eq(52).all()
    assert cleaned.loc[cleaned["heart_rate_imputed"], "heart_rate"].eq(80.5).all()
    pd.testing.assert_frame_equal(dataset.raw, original_snapshot)

    cleaned.loc[0, "patient_id"] = "CHANGED"
    assert dataset.raw.loc[0, "patient_id"] != "CHANGED"

    missing_column_dataset = PatientDataset(source_path)
    expect_value_error(lambda: missing_column_dataset.validate_required(["unknown_col"]))

    with tempfile.TemporaryDirectory() as temporary_directory:
        temp_dir = Path(temporary_directory)
        conflict_path = temp_dir / "conflict.csv"
        pd.DataFrame(
            [
                {"patient_id": "X1", "age": 20, "heart_rate": 70, "department": "Cardio"},
                {"patient_id": "X1", "age": 21, "heart_rate": 71, "department": "Cardio"},
            ]
        ).to_csv(conflict_path, index=False)
        expect_value_error(lambda: PatientDataset(conflict_path).cleaned())

        audit_path = temp_dir / "audit.json"
        dataset.save_audit(audit_path)
        with audit_path.open("r", encoding="utf-8") as audit_file:
            loaded_audit = json.load(audit_file)
        assert loaded_audit["row_count"] == 100
        assert loaded_audit["exact_duplicate_count"] == 1

    print("All tests passed.")


if __name__ == "__main__":
    main()
