import pandas as pd


def merge_datasets(file_1, file_2, output_file):
    """
    Merge two finance datasets and remove duplicates.
    """

    print("\nLoading datasets...\n")

    df1 = pd.read_csv(file_1)
    df2 = pd.read_csv(file_2)

    print(f"Dataset 1 Rows: {len(df1)}")
    print(f"Dataset 2 Rows: {len(df2)}")

    # Merge datasets
    merged_df = pd.concat([df1, df2], ignore_index=True)

    print(f"\nMerged Rows Before Cleaning: {len(merged_df)}")

    # Remove duplicates
    merged_df = merged_df.drop_duplicates(
        subset=["question"]
    )

    print(f"Merged Rows After Deduplication: {len(merged_df)}")

    # Reset index
    merged_df.reset_index(drop=True, inplace=True)

    # Save merged dataset
    merged_df.to_csv(output_file, index=False)

    print(f"\nMerged dataset saved to: {output_file}")

    return merged_df


if __name__ == "__main__":

    FILE_1 = "data/processed/finance_qa.csv"

    FILE_2 = "data/processed/generated_finance_qa.csv"

    OUTPUT_FILE = "data/processed/master_finance_qa.csv"

    merged_dataset = merge_datasets(
        FILE_1,
        FILE_2,
        OUTPUT_FILE
    )

    print("\nFinal Dataset Preview:\n")

    print(merged_dataset.head())