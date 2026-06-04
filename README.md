RAG PDF Assistant

This is a simple RAG (Retrieval-Augmented Generation) project that answers questions from a PDF file.

Technologies used:

Groq (LLM - Llama3)
HuggingFace (Embeddings)
ChromaDB (Vector Database)
LangChain

How it works:

PDF is loaded
Text is split into chunks
Chunks are converted into embeddings
Stored in ChromaDB
User asks a question
Relevant chunks are retrieved
LLM generates answer using that context

Setup:

Create virtual environment
python -m venv .venv
Activate environment
Windows: .venv\Scripts\activate
Install dependencies
pip install -r requirements.txt
Add API key in .env file
GROQ_API_KEY=your_api_key
Add your PDF inside data folder

Run:

Step 1: Process PDF
python app/data_processor.py

Step 2: Ask question
python app/query_processor.py