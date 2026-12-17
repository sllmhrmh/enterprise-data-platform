import pandas as pd
import pytest

from ingestion.validate import validate_customer_data


def test_validate_customer_data():

    df = pd.DataFrame({
        "customer_id": ["001", "002", None, "   "],
        "customer_city": [
            "Paris",
            "Lyon",
            "Marseille",
            "Nice"
        ]
    })

    valid_data, invalid_data = validate_customer_data(df)

    assert len(valid_data) == 2
    assert len(invalid_data) == 2

    assert valid_data["customer_id"].notna().all()


def test_missing_customer_id_column():

    df = pd.DataFrame({
        "customer_city": ["Paris", "Lyon"]
    })

    with pytest.raises(ValueError):
        validate_customer_data(df)