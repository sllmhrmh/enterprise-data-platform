from pathlib import Path
import pandas as pd


def save_quarantine_data(
    df: pd.DataFrame,
    output_path: str
) -> None:

    """
    Save invalid records to quarantine storage.

    Args:
        df: DataFrame containing invalid records.
        output_path: Destination CSV path.
    """

    if df.empty:
        print("No invalid records to quarantine.")
        return

    path = Path(output_path)

    path.parent.mkdir(parents=True, exist_ok=True)

    df.to_csv(path, index=False)

    print(
        f"Quarantine data saved: {path}"
    )

    print(
        f"Quarantined records: {len(df)}"
    )