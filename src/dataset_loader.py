import pandas as pd


def load_dataset(file_path):
    """
    Load finance Q&A dataset from CSV file.

    Parameters:
    file_path (str): Path to CSV dataset.

    Returns:
    pd.DataFrame: Loaded dataset.
    """

    try:
        dataset = pd.read_csv(file_path)

        print("=" * 50)
        print("Dataset Loaded Successfully")
        print("=" * 50)

        print(f"Total Rows    : {dataset.shape[0]}")
        print(f"Total Columns : {dataset.shape[1]}")

        print("\nColumns:")
        print(dataset.columns.tolist())

        return dataset

    except FileNotFoundError:
        print(f"File not found: {file_path}")

    except pd.errors.EmptyDataError:
        print("CSV file is empty.")

    except Exception as e:
        print(f"Unexpected error: {e}")

    return None


if __name__ == "__main__":

    FILE_PATH = "data/processed/finance_qa.csv"

    df = load_dataset(FILE_PATH)

    if df is not None:
        print("\nFirst 5 Rows:\n")
        print(df.head())