import os

from dotenv import load_dotenv
from openai import OpenAI

from src.retriever import search_documents

load_dotenv()

client = OpenAI(
    base_url="https://router.huggingface.co/v1",
    api_key=os.getenv("HF_API_KEY")
)


def format_chat_history(messages):

    history = []

    for msg in messages[-6:]:
        history.append(
            f"{msg['role']}: {msg['content']}"
        )

    return "\n".join(history)


def retrieve_context(question: str, k: int = 3):

    docs = search_documents(question, k)

    context = "\n\n".join(
        [doc.page_content for doc in docs]
    )

    return context, docs


def ask_finance_bot(question, messages):

    history = format_chat_history(messages)

    context, docs = retrieve_context(question)

    prompt = f"""
You are a professional financial analyst.

Answer ONLY using the provided context.

Rules:
- Use previous conversation when helpful.
- Do not invent information.
- If the answer is not in the context say:
"I don't have enough information."

Conversation History:
{history}

Retrieved Context:
{context}

Question:
{question}

Answer:
"""

    response = client.chat.completions.create(
        model="google/gemma-4-31B-it",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.2
    )

    answer = response.choices[0].message.content

    return answer, docs