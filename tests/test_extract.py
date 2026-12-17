import pandas as pd
import pytest

from ingestion.extract import extract_csv


def test_extract_csv(tmp_path):

    file_path = tmp_path / "customers.csv"

    test_data = pd.DataFrame({
        "customer_id": ["001", "002"],
        "customer_city": ["Paris", "Lyon"]
    })

    test_data.to_csv(file_path, index=False)

    result = extract_csv(str(file_path))

    assert len(result) == 2
    assert "customer_id" in result.columns


def test_extract_missing_file():

    with pytest.raises(FileNotFoundError):
        extract_csv("missing.csv")