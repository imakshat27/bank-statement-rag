# Bank Statement RAG

Bank Statement RAG is a Streamlit-based application designed to analyze bank statement PDFs. It extracts transaction data and allows users to ask natural language questions about their statements. For privacy and security, it uses a local Large Language Model (Qwen 2.5 7B via Ollama), ensuring your sensitive financial data never leaves your machine.

## Features

- **PDF Upload:** Upload your bank statement in PDF format directly through the UI.
- **Markdown Extraction:** Leverages `pymupdf4llm` to accurately extract tables and text from PDFs into a structured Markdown format.
- **Table-focused Chunking:** Specifically identifies and extracts table rows from the Markdown to focus on transaction data.
- **Custom Retrieval Engine:** Uses a custom keyword and date-matching scoring system to find the most relevant transactions based on your query.
- **Local LLM Integration:** Uses Ollama and the `qwen2.5:7b` model to accurately answer financial queries based on the retrieved context.

## Technology Stack

- **Frontend / UI:** [Streamlit](https://streamlit.io/)
- **PDF Parsing:** [PyMuPDF4LLM](https://github.com/pymupdf/pymupdf4llm)
- **Local LLM:** [Ollama](https://ollama.ai/) with the `qwen2.5:7b` model
- **Language:** Python 3.x

## Project Structure

```
bank-statement-rag/
├── app/
│   ├── llm/
│   │   └── qwen_client.py       # Handles interaction with Ollama
│   ├── parsing/
│   │   └── markdown_parser.py   # Extracts Markdown from PDFs
│   ├── rag/
│   │   ├── chunker.py           # Extracts table rows from Markdown
│   │   └── retriever.py         # Custom scoring & retrieval logic
│   └── main.py                  # Main Streamlit application
├── data/                        # Directory for data (e.g., uploaded PDFs)
├── requirements.txt             # Python dependencies
└── run.sh                       # Script to run the application (optional)
```

## Installation

1. **Clone the repository:**
   ```bash
   git clone <repository_url>
   cd bank-statement-rag
   ```

2. **Set up a virtual environment (recommended):**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Install and set up Ollama:**
   - Download and install [Ollama](https://ollama.com/download) for your operating system.
   - Pull the required model:
     ```bash
     ollama pull qwen2.5:7b
     ```

## Usage

1. Start the Streamlit application:
   ```bash
   streamlit run app/main.py
   ```
   *(Alternatively, you can add this command to `run.sh` and execute it)*

2. Open your web browser and go to the URL provided by Streamlit (usually `http://localhost:8501`).
3. Upload your bank statement PDF using the file uploader.
4. Preview the extracted Markdown.
5. Use the text input box to ask questions about your transactions (e.g., "What was my balance on 15-05-2023?", "How much did I spend on groceries?").

## Note

While the project includes dependencies like `llama-index` and `chromadb` in `requirements.txt`, the current implementation utilizes a lightweight custom chunking and retrieval approach optimized for table rows and exact date matching.
