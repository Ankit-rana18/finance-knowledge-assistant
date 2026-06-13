import pandas as pd


REQUIRED_COLUMNS = [
    "question",
    "answer",
    "category"
]


def validate_dataset(df):
    """
    Validate finance Q&A dataset.
    """

    print("\nStarting Dataset Validation...\n")

    # Check required columns
    missing_columns = [
        column for column in REQUIRED_COLUMNS
        if column not in df.columns
    ]

    if missing_columns:
        print(f"Missing Columns: {missing_columns}")
        return False

    print("All required columns exist.")

    # Check empty dataset
    if df.empty:
        print("Dataset is empty.")
        return False

    print(f"Dataset contains {len(df)} rows.")

    # Check question length
    short_questions = df[
        df["question"].str.len() < 5
    ]

    print(f"Short Questions Found: {len(short_questions)}")

    # Check answer length
    short_answers = df[
        df["answer"].str.len() < 5
    ]

    print(f"Short Answers Found: {len(short_answers)}")

    # Check unique categories
    categories = df["category"].unique()

    print("\nAvailable Categories:")
    print(categories)

    print("\nDataset Validation Completed Successfully")

    return True


if __name__ == "__main__":

    FILE_PATH = "data/processed/cleaned_finance_qa.csv"

    df = pd.read_csv(FILE_PATH)

    validation_status = validate_dataset(df)

    print(f"\nValidation Status: {validation_status}")