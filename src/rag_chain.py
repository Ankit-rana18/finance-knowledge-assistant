import os
from dotenv import load_dotenv
from openai import OpenAI

from retriever import search_documents

load_dotenv()

client = OpenAI(
    base_url="https://router.huggingface.co/v1",
    api_key=os.getenv("HF_API_KEY"),
)


def get_context(question: str, k: int = 3):

    docs = search_documents(question, k)

    context = "\n\n".join(
        [doc.page_content for doc in docs]
    )

    return context


def ask_finance_bot(question: str):

    context = get_context(question)

    prompt = f"""
YYou are a professional financial analyst.

Use ONLY the provided context.

Rules:
1. Do not invent information.
2. If context is insufficient, say:
   "I don't have enough information."
3. Keep answers concise and accurate.

Answer ONLY using the provided context.

If the answer is not present in the context,
say:
"I don't have enough information."

Context:
{context}

Question:
{question}

Answer:
"""

    response = client.chat.completions.create(
        model="google/gemma-4-31B-it",  # replace with working model
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        max_tokens=300
    )

    return response.choices[0].message.content


if __name__ == "__main__":

    question = "What is a mutual fund??"

    answer = ask_finance_bot(question)

    print("\nAnswer:\n")
    print(answer)