from backend.embeddings import get_embedding
from backend.vector_db import search

def search_candidates(query):
    query_embedding = get_embedding(query)
    results = search(query_embedding)

    return results