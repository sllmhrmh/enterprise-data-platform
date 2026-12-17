from pathlib import Path
import pandas as pd


def extract_csv(file_path: str) -> pd.DataFrame:
    """
    Extract data from a CSV file.

    Args:
        file_path: Path to the source CSV.

    Returns:
        A pandas DataFrame.
    """

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(
            f"Source file not found: {path}"
        )

    df = pd.read_csv(path)

    print(f"Successfully extracted: {path.name}")
    print(f"Rows: {len(df)}")
    print(f"Columns: {len(df.columns)}")

    return df