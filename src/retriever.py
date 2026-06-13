from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS


VECTOR_STORE_PATH = "vector_store"


def load_vector_store():

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    vector_store = FAISS.load_local(
        VECTOR_STORE_PATH,
        embeddings,
        allow_dangerous_deserialization=True
    )

    return vector_store


def search_documents(query: str, k: int = 3):

    vector_store = load_vector_store()

    retriever = vector_store.as_retriever(
    search_type="similarity",
    search_kwargs={"k": 3}
)
    docs = retriever.invoke(
        query
    )

    return docs


if __name__ == "__main__":

    query = "Explain mutual funds"

    results = search_documents(query)

    print("\nRetrieved Documents:\n")

    for idx, doc in enumerate(results, start=1):

        print("=" * 60)
        print(f"Result {idx}")

        print(doc.page_content)

        print("\nMetadata:")
        print(doc.metadata)

        print("=" * 60)