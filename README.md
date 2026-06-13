# 💰 Finance Knowledge Assistant

A Retrieval-Augmented Generation (RAG) based Finance Knowledge Assistant built using LangChain, FAISS, Google Gemma 4, and Hugging Face Inference APIs.

The application enables users to ask finance-related questions and receive context-aware responses grounded in a financial knowledge base rather than relying solely on LLM memory.

---

## 🚀 Features

* Finance-focused Question Answering
* Retrieval-Augmented Generation (RAG)
* Semantic Search using FAISS
* Google Gemma 4 Integration
* Conversational Memory
* Source Attribution
* Streamlit Chat Interface
* Hugging Face Router API Integration
* Vector Embedding Search
* Multi-turn Financial Conversations

---

## 🏗️ Architecture

```text
User Question
      │
      ▼
FAISS Retriever
      │
      ▼
Relevant Finance Documents
      │
      ▼
Prompt Engineering Layer
      │
      ▼
Google Gemma 4 (HF Router)
      │
      ▼
Generated Response
      │
      ▼
Source Attribution + Memory
```

---

## 🛠️ Tech Stack

### Generative AI

* Google Gemma 4
* Hugging Face Inference Router
* LangChain

### Retrieval

* FAISS
* SentenceTransformers
* Semantic Search

### Backend

* Python
* OpenAI SDK (HF Router Compatible)

### Frontend

* Streamlit

### Data Processing

* Pandas
* NumPy

---

## 📂 Project Structure

```text
finance-knowledge-assistant/
│
├── app.py
├── requirements.txt
├── pyproject.toml
├── uv.lock
├── README.md
│
├── Data/
│   └── finance_knowledge.csv
│
├── src/
│   ├── embed_doc.py
│   ├── retriever.py
│   ├── langchain_rag.py
│   ├── rag_chain.py
│   ├── finance_chain.py
│   └── text_context.py
│
└── vector_store/
    ├── index.faiss
    └── index.pkl
```

---

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/Ankit-rana18/finance-knowledge-assistant.git

cd finance-knowledge-assistant
```

Install dependencies:

```bash
uv pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file in the root directory:

```env
HF_API_KEY=your_huggingface_api_key
```

---

## ▶️ Run the Application

```bash
streamlit run app.py
```

Open your browser:

```text
http://localhost:8501
```

---

## 📊 Sample Questions

* What is inflation?
* What is market capitalization?
* Explain mutual funds.
* What is a P/E ratio?
* How do interest rates affect stock prices?
* What is diversification in investing?

---

## 🎯 Key Highlights

* Built a finance-domain RAG assistant using LangChain and FAISS.
* Implemented semantic document retrieval using SentenceTransformers embeddings.
* Integrated Google Gemma 4 through Hugging Face Router APIs.
* Developed conversational memory for multi-turn interactions.
* Added source attribution for explainable AI responses.
* Designed an interactive Streamlit-based chat application.

---

## 🔮 Future Enhancements

* PDF Annual Report Analysis
* Financial News Summarization
* Portfolio Risk Assessment
* Stock Market Research Agent
* Multi-Agent Financial Assistant
* Evaluation using RAGAS
* Deployment on Streamlit Cloud

---

## 👨‍💻 Author

**Ankit Rana**

M.Sc Data Science, VIT

LinkedIn: https://linkedin.com/in/ankit-rana-1aa386253

GitHub: https://github.com/Ankit-rana18
