import pandas as pd


finance_samples = [

    {
        "question": "What is a balance sheet?",
        "answer": "A balance sheet shows a company's assets, liabilities, and shareholder equity.",
        "category": "accounting"
    },

    {
        "question": "What is a dividend?",
        "answer": "A dividend is a portion of company profits paid to shareholders.",
        "category": "stocks"
    },

    {
        "question": "What is a bull market?",
        "answer": "A bull market refers to a period of rising stock prices.",
        "category": "trading"
    },

    {
        "question": "What is a bear market?",
        "answer": "A bear market refers to a period of declining stock prices.",
        "category": "trading"
    },

    {
        "question": "What is liquidity?",
        "answer": "Liquidity measures how easily an asset can be converted into cash.",
        "category": "finance"
    },

    {
        "question": "What is compound interest?",
        "answer": "Compound interest is interest calculated on both principal and accumulated interest.",
        "category": "banking"
    },

    {
        "question": "What is market capitalization?",
        "answer": "Market capitalization is the total market value of a company's outstanding shares.",
        "category": "valuation"
    }

]


def generate_dataset():

    df = pd.DataFrame(finance_samples)

    print("\nGenerated Finance Dataset:\n")

    print(df)

    output_path = "data/processed/generated_finance_qa.csv"

    df.to_csv(output_path, index=False)

    print(f"\nDataset saved to: {output_path}")


if __name__ == "__main__":

    generate_dataset()