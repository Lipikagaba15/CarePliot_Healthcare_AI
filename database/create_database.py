import os
import sqlite3
import pandas as pd

from config import DATASET_PATH, DATABASE_PATH


def clean_column_names(df):
    """
    Clean all column names
    """

    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
        .str.replace("-", "_")
        .str.replace("(", "")
        .str.replace(")", "")
    )

    return df


def create_database():

    print("=" * 50)
    print("Healthcare Database Creation")
    print("=" * 50)

    if not os.path.exists(DATASET_PATH):

        print("Dataset not found!")
        print(DATASET_PATH)

        return

    print("\nReading dataset...")

    df = pd.read_csv(DATASET_PATH)

    df = clean_column_names(df)

    print(f"Rows    : {len(df)}")
    print(f"Columns : {len(df.columns)}")

    os.makedirs(os.path.dirname(DATABASE_PATH), exist_ok=True)

    conn = sqlite3.connect(DATABASE_PATH)

    df.to_sql(
        "patients",
        conn,
        if_exists="replace",
        index=False
    )

    conn.commit()

    conn.close()

    print("\nDatabase Created Successfully!")

    print(f"\nDatabase Location:\n{DATABASE_PATH}")

    print("\nColumns:\n")

    for column in df.columns:
        print("-", column)

    print("\nDone!")


if __name__ == "__main__":
    create_database()