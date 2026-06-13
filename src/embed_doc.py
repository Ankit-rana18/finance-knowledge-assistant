import pandas as pd

from langchain_core.documents import Document
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS


def build_vector_store():

    df = pd.read_csv(
    "data/processed/master_finance_qa.csv"
)
    documents = []

    for _, row in df.iterrows():

        doc = Document(
            page_content=f"""
                Question: {row['question']}

                Answer: {row['answer']}
                """,
                metadata={
                    "category": row["category"]
                }
            )

        documents.append(doc)

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    vector_store = FAISS.from_documents(
        documents,
        embeddings
    )

    vector_store.save_local(
        "vector_store"
    )

    print(
        f"Stored {len(documents)} documents"
    )


if __name__ == "__main__":

    build_vector_store()