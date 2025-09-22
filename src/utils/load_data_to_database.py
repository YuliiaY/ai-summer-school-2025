import os

from langchain_community.document_loaders import PyPDFLoader
from langchain_community.vectorstores import Qdrant
from langchain_core.documents import Document
from langchain_huggingface import HuggingFaceEmbeddings
from qdrant_client import QdrantClient

print("starting script to create Qdrant database and load PDF...")
print("starting to load PDF...")
# Load PDF file using markitdown
file_folder = "data/"
documents = []
for filename in os.listdir(file_folder):
    if filename.endswith(".pdf"):
        file_path = os.path.join(file_folder, filename)
        loader = PyPDFLoader(file_path)
        raw_pages = loader.load()
        for page in raw_pages:
            # Add document ID to metadata
            page.metadata['file_name'] = filename
            documents.append(Document(page_content=page.page_content, metadata=page.metadata))

print(f"Loaded {len(documents)} sentence-based chunks from the PDF.")
# Create embeddings
print("starting to create embeddings...")
embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

# Create Qdrant client and collection
print("starting to create Qdrant client and collection...")
client = QdrantClient(url="http://localhost:6333")  # Connect to Qdrant running in Docker
collection_name = "pdf_collection"

# Create vectorstore and add documents
print("starting to create vectorstore and add documents...")
vectorstore = Qdrant.from_documents(
    documents,
    embeddings,
    collection_name=collection_name,
    url="http://localhost:6333",
)

print(f"Loaded {len(documents)} documents into Qdrant collection '{collection_name}'.")

# Example: Search for a query
query = "What module gibt es in Mechatronik master?"
results = vectorstore.similarity_search(query, k=10)
for i, doc in enumerate(results):
    print(f"Result {i+1} (file_name: {doc.metadata.get('file_name')}, page_number: {doc.metadata.get('page_number')}):\n{doc.page_content}\n")