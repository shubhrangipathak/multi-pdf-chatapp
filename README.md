# 📚 Multi-PDF ChatApp AI Agent

An AI-powered PDF research assistant that lets you upload multiple PDF documents, ask questions, generate summaries, and compare information across documents — using Retrieval-Augmented Generation (RAG) and an AI agent.

**Live Demo:** (https://chatapp-multipdf.streamlit.app/)

**GitHub Repository:** https://github.com/shubhrangipathak/multi-pdf-chatapp

---

## ✨ Features

- **Multiple PDF Uploads:** Upload and process multiple PDF documents.
- **Text Extraction:** Extract readable text from uploaded PDFs.
- **Text Chunking:** Split extracted content into smaller chunks for efficient retrieval.
- **Embeddings:** Generate vector embeddings using Nomic Embed Text.
- **Semantic Search:** Retrieve relevant document sections based on the meaning of a question.
- **RAG-based Question Answering:** Generate answers grounded in the uploaded documents.
- **Source References:** Display the source PDF and page number used to answer questions.
- **Conversation History:** Maintain context across a conversation.
- **Document Summarization:** Generate summaries of uploaded PDFs.
- **Document Comparison:** Compare information across two documents.
- **AI Agent:** Use tool calling to select and execute document-search, comparison, and summarization tasks.

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core application logic |
| Streamlit | Interactive user interface |
| Ollama | Run language and embedding models |
| Qwen 2.5 3B | Local language model |
| Nomic Embed Text | Text embedding generation |
| PyPDF | PDF text extraction |
| uv | Python dependency and environment management |

---

## 🏗️ Architecture

The application follows a Retrieval-Augmented Generation (RAG) architecture.

```text
              User
               |
               v
        Streamlit Interface
               |
               v
          PDF Upload
               |
               v
        PDF Text Extraction
               |
               v
          Text Chunking
               |
               v
       Embedding Generation
        (Nomic Embed Text)
               |
               v
          Vector Store
               |
               v
        Semantic Search
               |
               v
       Relevant PDF Context
               |
               v
       Qwen 2.5 3B (Ollama)
               |
               v
        Generated Answer
               |
               v
       Answer with Sources
```

### How it works

1. **Upload:** The user uploads one or more PDF files through the Streamlit interface.
2. **Extraction:** PyPDF extracts readable text from each PDF page.
3. **Chunking:** The extracted text is divided into smaller overlapping chunks.
4. **Embedding:** Nomic Embed Text converts the chunks into numerical vector representations.
5. **Storage:** The generated vectors and document metadata are stored in the application's in-memory vector store.
6. **Retrieval:** When a user asks a question, the application generates a query embedding and finds the most relevant chunks using cosine similarity.
7. **Generation:** The retrieved content is passed to Qwen 2.5 3B through Ollama to generate a context-based response.
8. **Sources:** The application displays the relevant document names and page references.

---

## 🤖 AI Agent Capabilities

The application includes a tool-calling AI agent with three main tools:

| Tool | Function |
|---|---|
| `search_uploaded_documents` | Searches uploaded PDFs for relevant information. |
| `compare_documents` | Retrieves relevant content from two PDFs for comparison. |
| `summarize_uploaded_document` | Generates a summary of a selected PDF. |

The agent determines which tool is appropriate for the user's request and uses its output to formulate a response.

---

## ⚙️ Local Installation and Setup

### Prerequisites

- Python 3.13
- [Ollama](https://ollama.com/)
- [uv](https://docs.astral.sh/uv/)
- Git

### 1. Clone the repository

```bash
git clone https://github.com/shubhrangipathak/multi-pdf-chatapp.git

cd multi-pdf-chatapp
```

### 2. Install dependencies

```bash
uv sync
```

### 3. Download the required models

```bash
ollama pull qwen2.5:3b
ollama pull nomic-embed-text
```

### 4. Configure environment variables

Create a `.env` file in the root directory:

```env
CHAT_MODEL=qwen2.5:3b
EMBEDDING_MODEL=nomic-embed-text
```

### 5. Run the application

Make sure Ollama is running, then execute:

```bash
uv run streamlit run app.py
```

The application will open in your browser.

---

## ☁️ Deployment – Streamlit Community Cloud

The application can be deployed using Streamlit Community Cloud and connected directly to its GitHub repository.

### Deployment Steps

1. Push the latest project changes to GitHub.
2. Visit [Streamlit Community Cloud](https://share.streamlit.io/).
3. Sign in using your GitHub account.
4. Select **Create App**.
5. Choose the repository:
   `shubhrangipathak/multi-pdf-chatapp`
6. Select the branch: `main`.
7. Set the main file path to: `app.py`.
8. In Advanced Settings, select Python 3.13 to match the project configuration.
9. Click **Deploy**.

After deployment, Streamlit provides a public application URL that can be shared with others.

### Important: Ollama Model Availability

The application currently uses Ollama to run Qwen 2.5 3B and Nomic Embed Text locally.

Streamlit Community Cloud runs the application on a remote server. It does not automatically have access to Ollama or the models installed on your personal computer.

Therefore, deploying the application hosts the Streamlit interface, but the PDF embedding and AI response features require a separately configured, cloud-accessible Ollama service or another compatible model-inference setup.

The current code uses Ollama's default local connection, so cloud model connectivity is a necessary future improvement.

---

## ⚠️ Current Limitations

- The current vector store is maintained in application memory.
- Uploaded documents and generated embeddings are not persistently stored.
- Scanned PDFs and image-only pages require OCR, which is not currently implemented.
- AI functionality depends on Ollama and the availability of the required models.
- The application is designed as a learning and portfolio project, not yet as a production-scale document platform.

---

## 🚀 Future Improvements

- Persistent vector database integration.
- OCR support for scanned PDFs.
- Cloud-compatible model inference.
- Improved document comparison.
- Streaming AI responses.
- Better error handling and input validation.
- Automated testing and evaluation of retrieval quality.
- Improved UI and document management.

---

## 👩‍💻 Author

**Shubhrangi Pathak**

- GitHub: https://github.com/shubhrangipathak

---

*Built to explore Retrieval-Augmented Generation, local LLMs, semantic search, and AI agents through a practical document-question-answering application.*