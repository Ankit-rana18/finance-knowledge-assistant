import os
from dotenv import load_dotenv

from openai import OpenAI
from langchain_core.prompts import PromptTemplate

load_dotenv()

client = OpenAI(
    base_url="https://router.huggingface.co/v1",
    api_key=os.getenv("HF_API_KEY"),
)

finance_prompt = PromptTemplate(
    input_variables=["question"],
    template="""
You are a professional financial analyst.

Answer the user's question accurately and clearly.
If you don't know, say so.

Question:
{question}

Answer:
"""
)

def ask_finance_bot(question: str):

    prompt = finance_prompt.format(
        question=question
    )

    response = client.chat.completions.create(
        model="google/gemma-4-31B-it",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        max_tokens=300,
    )

    return response.choices[0].message.content


if __name__ == "__main__":

    question = "What is inflation?"

    answer = ask_finance_bot(question)

    print("\nAnswer:\n")
    print(answer)