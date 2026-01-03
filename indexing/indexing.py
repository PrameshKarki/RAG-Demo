#  Indexing: a pipeline for ingesting data from a source and indexing it. This usually happens in a separate process. 
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from qdrant_client import QdrantClient
from langchain_qdrant import QdrantVectorStore
from dotenv import load_dotenv
from pathlib import Path

load_dotenv()

pdf_path=Path(__file__).parent.parent / "data" / "nodejsnote.pdf"

# Load Documents
loader=PyPDFLoader(pdf_path,mode="single")
docs=loader.load()

# Split Documents in Chunks
text_splitter=RecursiveCharacterTextSplitter(chunk_size=1000,chunk_overlap=200,)
chunks=text_splitter.split_documents(docs)

print(f"Splitted {len(docs)} documents into {len(chunks)} chunks")

# Vector Embeddings
embedding_model=OpenAIEmbeddings(
    model="text-embedding-3-large",
)

# Vector Database
qdrant_client=QdrantClient(
    url="http://localhost:6333",
)
qdrant_vector_store=QdrantVectorStore.from_documents(
    documents=chunks,
    url="http://localhost:6333",
    collection_name="nodejs_notes",
    embedding=embedding_model,
)

print(f"Indexed {len(chunks)} chunks into Qdrant")


