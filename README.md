# 📄 PDF RAG Chatbot (Ollama + ChromaDB)

A **fully local Retrieval-Augmented Generation (RAG)** chatbot that answers questions **strictly from a given PDF** using open-source models and tools.

This project runs **100% offline** and is safe for private documents.

---

## 🧠 Tech Stack

- **LLM**: Ollama → `llama3.2:3b`
- **Embeddings**: Ollama → `nomic-embed-text:v1.5`
- **Vector Database**: ChromaDB (persistent, local)
- **Framework**: LangChain
- **Interface**: CLI (Command Line)

---

## 🚀 Features

- ✅ Fully local (no OpenAI / no API keys)
- 🔒 PDF-level isolation (no cross-document leakage)
- 💾 Persistent vector storage
- 🧩 Modular & production-ready codebase
- 🧪 Retrieval testing mode
- 🧠 Strict context grounding (no hallucinations)

---

## 📁 Project Structure

pdf-rag-ollama/
│
├── app.py # Entry point
├── chatbot/
│ ├── init.py
│ ├── pdf_loader.py # PDF loading & chunking
│ ├── vectorstore.py # ChromaDB + embeddings
│ ├── rag_chain.py # RAG pipeline
│ └── chatbot.py # Chatbot orchestration
│
├── chroma_db/ # Persistent vector database
├── requirements.txt
└── README.md

yaml
Copy code

---

## 🛠️ Installation

### 1️⃣ Install Ollama

Download and install Ollama from:

https://ollama.com

Verify installation:

```bash
ollama --version
2️⃣ Pull Required Models
bash
Copy code
ollama pull llama3.2:3b
ollama pull nomic-embed-text:v1.5
3️⃣ Install Python Dependencies
bash
Copy code
pip install -r requirements.txt
Python 3.9+ recommended

▶️ Running the Application
From the project root:

bash
Copy code
python app.py
You will be prompted to enter the path to a PDF file.

💬 Usage
Ask Questions
Just type your question and press Enter.

Commands
Command	Description
test: <query>	Inspect retrieved chunks
exit or quit	Exit the application

🧠 How It Works
The PDF is loaded and split into overlapping text chunks

Each chunk is embedded using nomic-embed-text:v1.5

Chunks are stored in ChromaDB with a unique pdf_id

Queries retrieve only chunks matching the same pdf_id

The LLM answers strictly from retrieved context

If the answer is missing, the model explicitly says so

🔒 Safety & Accuracy Guarantees
❌ No external knowledge allowed

📄 Answers come only from the PDF

🧾 Metadata-based filtering prevents cross-PDF leakage

🛑 If context is insufficient, the assistant refuses to guess

🧪 Testing Retrieval
To see what chunks are being retrieved:

text
Copy code
test: your query here
This helps debug embeddings and relevance.

📌 Future Improvements
Streaming responses

Multi-PDF chat sessions

Hybrid search (BM25 + Vector)

Web UI (Streamlit / FastAPI)

GPU acceleration & quantization

Authentication & access control

📄 License
MIT License
Free to use for personal and commercial projects.

⭐ Acknowledgements
Ollama

LangChain

ChromaDB

Meta LLaMA

Nomic AI