"""Run the patient dataset audit and cleaning demonstration."""

from pathlib import Path

import pandas as pd

from patient_dataset import PatientDataset


def main():
    """Run the demonstration and report common input/output errors."""
    project_dir = Path(__file__).resolve().parent
    source_path = project_dir / "data" / "patients_messy.csv"
    output_dir = project_dir / "output"
    audit_path = output_dir / "audit.json"
    cleaned_path = output_dir / "patients_clean.csv"

    try:
        dataset = PatientDataset(source_path)
        audit = dataset.audit()
        print("Patient Dataset Audit")
        print(f"Original rows: {audit['row_count']}")
        print(f"Original columns: {audit['column_count']}")
        print(f"Exact duplicates to remove: {audit['exact_duplicate_count']}")
        print(f"Invalid age values: {audit['invalid_value_counts']['age']}")
        print(
            "Invalid heart-rate values: "
            f"{audit['invalid_value_counts']['heart_rate']}"
        )

        cleaned = dataset.cleaned()
        output_dir.mkdir(parents=True, exist_ok=True)
        dataset.save_audit(audit_path)
        cleaned.to_csv(cleaned_path, index=False)

        print("\nCleaning completed")
        print(f"Cleaned rows: {len(cleaned)}")
        print(f"Age values imputed: {int(cleaned['age_imputed'].sum())}")
        print(
            "Heart-rate values imputed: "
            f"{int(cleaned['heart_rate_imputed'].sum())}"
        )
        print("\nCleaned data summary:")
        print(cleaned.describe(include="all").to_string())
        print(f"\nSaved: {audit_path.relative_to(project_dir)}")
        print(f"Saved: {cleaned_path.relative_to(project_dir)}")
    except FileNotFoundError:
        print(f"Error: CSV file not found: {source_path}")
    except pd.errors.EmptyDataError:
        print("Error: the CSV file is empty.")
    except pd.errors.ParserError as error:
        print(f"Error: could not parse the CSV file: {error}")
    except ValueError as error:
        print(f"Data validation error: {error}")
    except OSError as error:
        print(f"File-system error: {error}")


if __name__ == "__main__":
    main()
