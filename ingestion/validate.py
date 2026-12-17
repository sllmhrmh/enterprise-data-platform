import pandas as pd


def validate_customer_data(
    df: pd.DataFrame
) -> tuple[pd.DataFrame, pd.DataFrame]:

    """
    Validate customer records using multiple data quality rules.

    Returns:
        valid_data: Records passing all validation rules.
        invalid_data: Records failing one or more validation rules.
    """

    required_columns = [
        "customer_id",
        "customer_unique_id",
        "customer_city",
        "customer_state",
        "customer_country",
        "customer_email",
        "registration_date",
        "customer_status"
    ]

    allowed_status = ["active", "inactive"]

    # Check required columns
    missing_columns = [
        column for column in required_columns
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    # Create a copy to preserve original data
    data = df.copy()

    # Normalize empty strings into missing values
    for column in required_columns:
        data[column] = data[column].replace(
            r"^\s*$", pd.NA, regex=True
        )

    # Initialize validation errors
    errors = pd.DataFrame(
        "", index=data.index, columns=["validation_errors"]
    )

    # Rule 1: Required fields
    for column in required_columns:
        mask = data[column].isna()

        errors.loc[mask, "validation_errors"] += (
            f"Missing {column}; "
        )

    # Rule 2: Duplicate customer IDs
    duplicate_mask = (
        data["customer_id"].notna()
        & data["customer_id"].duplicated(keep=False)
    )

    errors.loc[
        duplicate_mask, "validation_errors"
    ] += "Duplicate customer_id; "

    # Rule 3: Email format
    email_pattern = r"^[^@\s]+@[^@\s]+\.[^@\s]+$"

    invalid_email = (
        data["customer_email"].notna()
        & ~data["customer_email"].str.match(email_pattern)
    )

    errors.loc[
        invalid_email, "validation_errors"
    ] += "Invalid email format; "

    # Rule 4: Allowed customer status
    invalid_status = (
        data["customer_status"].notna()
        & ~data["customer_status"].isin(allowed_status)
    )

    errors.loc[
        invalid_status, "validation_errors"
    ] += "Invalid customer status; "

    # Rule 5: Registration date
    parsed_dates = pd.to_datetime(
        data["registration_date"],
        errors="coerce"
    )

    invalid_date = parsed_dates.isna()

    errors.loc[
        invalid_date, "validation_errors"
    ] += "Invalid registration date; "

    # Separate valid and invalid records
    invalid_mask = errors["validation_errors"] != ""

    valid_data = data.loc[~invalid_mask].copy()

    invalid_data = data.loc[invalid_mask].copy()

    invalid_data["validation_errors"] = (
        errors.loc[invalid_mask, "validation_errors"]
    )

    print(f"Total records: {len(data)}")
    print(f"Valid records: {len(valid_data)}")
    print(f"Invalid records: {len(invalid_data)}")

    return valid_data, invalid_data