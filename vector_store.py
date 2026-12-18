import math
import ollama

from config import EMBEDDING_MODEL


def create_embeddings(texts):
    if not texts:
        return []

    response = ollama.embed(
        model=EMBEDDING_MODEL,
        input=texts
    )

    return response.embeddings


def create_vector_store(chunks):
    texts = [
        "search_document: " + chunk["page_content"]
        for chunk in chunks
    ]

    embeddings = []

    batch_size = 32

    for start in range(0, len(texts), batch_size):
        batch = texts[start:start + batch_size]
        embeddings.extend(create_embeddings(batch))

    vector_store = []

    for chunk, embedding in zip(chunks, embeddings):
        vector_store.append({
            "page_content": chunk["page_content"],
            "metadata": chunk["metadata"],
            "embedding": embedding
        })

    return vector_store


def cosine_similarity(vector_one, vector_two):
    dot_product = sum(
        a * b for a, b in zip(vector_one, vector_two)
    )

    magnitude_one = math.sqrt(sum(a * a for a in vector_one))
    magnitude_two = math.sqrt(sum(b * b for b in vector_two))

    if magnitude_one == 0 or magnitude_two == 0:
        return 0

    return dot_product / (magnitude_one * magnitude_two)


def search_documents(
    vector_store,
    question,
    top_k=5,
    source_filter=None
):
    if not vector_store:
        return []

    query_response = ollama.embed(
        model=EMBEDDING_MODEL,
        input="search_query: " + question
    )

    query_embedding = query_response.embeddings[0]

    results = []

    for item in vector_store:
        source = item["metadata"]["source"]

        if source_filter and source.lower() != source_filter.lower():
            continue

        score = cosine_similarity(
            query_embedding,
            item["embedding"]
        )

        results.append({
            "page_content": item["page_content"],
            "metadata": item["metadata"],
            "score": score
        })

    results.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    return results[:top_k]