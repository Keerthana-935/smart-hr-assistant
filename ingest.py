import os
from dotenv import load_dotenv
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_community.vectorstores import Chroma

load_dotenv()

# 1. Load the text file
loader = TextLoader("documents/company_policy.txt")
documents = loader.load()
print(f"Loaded {len(documents)} document(s)")

# 2. Split into chunks
splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)
chunks = splitter.split_documents(documents)
for i, doc in enumerate(chunks):
    doc.metadata["source"] = "company_policy.txt"
    doc.metadata["chunk"] = i
print(f"Split into {len(chunks)} chunks")

# 3. Create embeddings
embeddings = GoogleGenerativeAIEmbeddings(
    model="models/gemini-embedding-001",
    google_api_key=os.getenv("GEMINI_API_KEY")
)

# 4. Store in ChromaDB
vectorstore = Chroma.from_documents(
    documents=chunks,
    embedding=embeddings,
    persist_directory="chroma_db"
)

print("✅ Documents embedded and stored in ChromaDB!")