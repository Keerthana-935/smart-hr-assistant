from fastapi import FastAPI
from pydantic import BaseModel
from dotenv import load_dotenv
from google import genai
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_community.vectorstores import Chroma
import os

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

embeddings = GoogleGenerativeAIEmbeddings(
    model="models/gemini-embedding-001",
    google_api_key=os.getenv("GEMINI_API_KEY")
)

vectorstore = Chroma(
    persist_directory="chroma_db",
    embedding_function=embeddings
)

app = FastAPI()


class Question(BaseModel):
    question: str


@app.get("/")
def home():
    return {"message": "Smart HR Assistant is running!"}


@app.post("/ask")
def ask(data: Question):

    docs = vectorstore.similarity_search_with_score(
    data.question,
    k=3
)
    context = "\n\n".join(doc.page_content for doc, score in docs)

    prompt = f"""
Answer ONLY using the company policy below.

Company Policy:
{context}

Question:
{data.question}

If the answer is not in the policy, say:
"I couldn't find that information in the company policy."
"""

    response = client.models.generate_content(
         model="gemini-3.1-flash-lite",
        contents=prompt
    )

    return {
    "question": data.question,
    "answer": response.text,
    "sources": [
    {
        "source": doc.metadata["source"],
        "chunk": doc.metadata["chunk"],
        "score": score,
        "content": doc.page_content
    }
    for doc, score in docs
]
}