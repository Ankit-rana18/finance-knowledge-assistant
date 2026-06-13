from retriever import search_documents

query = "What is inflation?"

docs = search_documents(query)

print("\nRetrieved Documents:\n")

for i, doc in enumerate(docs, start=1):
    print(f"\nResult {i}")
    print("-" * 50)
    print(doc.page_content)