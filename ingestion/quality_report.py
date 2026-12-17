import pandas as pd
from pathlib import Path


def generate_quality_report(
    total_records: int,
    valid_data: pd.DataFrame,
    invalid_data: pd.DataFrame,
    output_path: str
) -> pd.DataFrame:

    """
    Generate a data quality report.

    The report includes:
    - Total records
    - Valid records
    - Invalid records
    - Data quality rate
    - Error frequency
    """

    valid_records = len(valid_data)
    invalid_records = len(invalid_data)

    # Calculate data quality rate
    quality_rate = (
        valid_records / total_records * 100
        if total_records > 0
        else 0
    )

    # Extract individual validation errors
    if not invalid_data.empty:

        error_counts = (
            invalid_data["validation_errors"]
            .str.rstrip("; ")
            .str.split("; ")
            .explode()
            .value_counts()
        )

    else:
        error_counts = pd.Series(dtype="int64")

    # Create report
    report = pd.DataFrame({
        "metric": [
            "total_records",
            "valid_records",
            "invalid_records",
            "data_quality_rate"
        ],
        "value": [
            total_records,
            valid_records,
            invalid_records,
            round(quality_rate, 2)
        ]
    })

    # Save summary report
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)

    report.to_csv(path, index=False)

    # Display summary
    print("\n========== DATA QUALITY REPORT ==========")

    print(f"Total records      : {total_records}")
    print(f"Valid records      : {valid_records}")
    print(f"Invalid records    : {invalid_records}")
    print(f"Data quality rate  : {quality_rate:.2f}%")

    print("\n---------- VALIDATION ERROR DETAILS ----------")

    if error_counts.empty:
        print("No validation errors found.")

    else:
        for error, count in error_counts.items():
            print(f"{error}: {count}")

    print(f"\nReport saved to: {path}")

    return report