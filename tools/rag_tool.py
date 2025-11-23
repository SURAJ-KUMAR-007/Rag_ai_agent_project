from rag_engine import query_document

def rag_search_tool(query: str) -> str:
    """
    Search the vector database for relevant document chunks.
    """
    try:
        results = query_document(query)
        return results if results.strip() else "No relevant info found in documents."
    except Exception as e:
        return f"RAG Tool Error: {e}"
