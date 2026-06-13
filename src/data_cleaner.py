import pandas as pd


def clean_dataset(df):
    """
    Clean finance Q&A dataset.
    """

    print("\nStarting Data Cleaning...\n")

    # Remove duplicate rows
    initial_rows = len(df)

    df = df.drop_duplicates()

    duplicates_removed = initial_rows - len(df)

    print(f"Duplicates Removed: {duplicates_removed}")

    # Remove rows with missing values
    null_rows_before = df.isnull().sum().sum()

    df = df.dropna()

    null_rows_after = df.isnull().sum().sum()

    print(f"Null Values Removed: {null_rows_before - null_rows_after}")

    # Normalize text columns
    text_columns = ["question", "answer", "category"]

    for column in text_columns:
        df[column] = df[column].astype(str).str.strip()

    # Convert category names to lowercase
    df["category"] = df["category"].str.lower()

    print("\nData Cleaning Completed Successfully")

    return df


if __name__ == "__main__":

    FILE_PATH = "data/processed/finance_qa.csv"

    df = pd.read_csv(FILE_PATH)

    cleaned_df = clean_dataset(df)

    print("\nCleaned Dataset Preview:\n")
    print(cleaned_df.head())

    # Save cleaned dataset
    cleaned_df.to_csv(
        "data/processed/cleaned_finance_qa.csv",
        index=False
    )

    print("\nCleaned dataset saved successfully.")