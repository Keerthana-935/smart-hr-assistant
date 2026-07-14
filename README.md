# Smart HR Assistant 🤖

A Retrieval-Augmented Generation (RAG) application that answers employee HR policy questions using Google Gemini, LangChain, ChromaDB, and FastAPI.

---

## Features

- Ask questions about company HR policies
- Semantic search using ChromaDB
- Google Gemini Embeddings
- Gemini LLM for answer generation
- FastAPI REST API
- Dockerized application
- Returns retrieved source documents with every answer

---

## Tech Stack

- Python
- FastAPI
- LangChain
- Google Gemini API
- ChromaDB
- Docker
- Git & GitHub

---

## Project Structure

```
smart-hr-assistant/
│
├── app/
│   ├── main.py
│   └── test.py
│
├── documents/
│   └── company_policy.txt
│
├── ingest.py
├── requirements.txt
├── Dockerfile
├── .dockerignore
├── .gitignore
└── README.md
```

---

## How It Works

1. Load company HR policy documents.
2. Split the document into chunks.
3. Generate embeddings using Google Gemini.
4. Store embeddings in ChromaDB.
5. Retrieve the most relevant chunks based on the user's question.
6. Send the retrieved context to Gemini.
7. Return the generated answer along with the retrieved source.

---

## Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/smart-hr-assistant.git
```

Go to the project folder:

```bash
cd smart-hr-assistant
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it:

Windows

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file:

```text
GEMINI_API_KEY=YOUR_API_KEY
```

---

## Build Vector Database

```bash
python ingest.py
```

---

## Run the API

```bash
uvicorn app.main:app --reload
```

Open:

```
http://127.0.0.1:8000/docs
```

---

## Docker

Build the Docker image:

```bash
docker build -t smart-hr-assistant .
```

Run the container:

```bash
docker run --env-file .env -p 8000:8000 smart-hr-assistant
```

---

## Example API Request

```json
{
  "question": "Can I work from home?"
}
```

---

## Example Response

```json
{
  "question": "Can I work from home?",
  "answer": "Employees can work from home 2 days per week with manager approval.",
  "sources": [
    {
      "source": "company_policy.txt",
      "chunk": 0
    }
  ]
}
```

---

## Future Improvements

- Multi-document support
- PDF document ingestion
- Authentication
- Chat interface
- Cloud deployment (Google Cloud Run)

---

## Author

Keerthana L
