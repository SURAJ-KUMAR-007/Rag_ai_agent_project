import chromadb
from chromadb.utils import embedding_functions
from langchain_text_splitters import RecursiveCharacterTextSplitter

# 1) Create / load chroma client (stored in folder "chroma_db")
client = chromadb.PersistentClient(path="chroma_db")

# 2) Use a free embedding model (SentenceTransformer under the hood)
embedding_fn = embedding_functions.DefaultEmbeddingFunction()

# 3) Create / get collection and attach embedding function here
collection = client.get_or_create_collection(
    name="documents",
    embedding_function=embedding_fn,     # <--- important
    metadata={"hnsw:space": "cosine"}
)


def store_document(text: str, doc_id: str):
    """
    Split the document into chunks and store in ChromaDB.
    Embeddings are handled automatically by the collection.
    """
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )

    chunks = splitter.split_text(text)

    ids = [f"{doc_id}_{i}" for i in range(len(chunks))]

    # We DON'T compute embeddings manually now.
    # Chroma will call embedding_fn internally.
    collection.add(
        documents=chunks,
        ids=ids,
    )

    print(f"[RAG] Stored {len(chunks)} chunks for document: {doc_id}")


def query_document(query: str, k: int = 3) -> str:
    """
    Perform vector search and return top k chunks as a single string.
    """
    results = collection.query(
        query_texts=[query],   # we just pass text, embeddings done inside
        n_results=k
    )

    docs = results.get("documents", [[]])[0]
    if not docs:
        return "No relevant information found in the stored documents."

    return "\n\n".join(docs)
