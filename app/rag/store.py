import chromadb

_client = chromadb.PersistentClient(path="./chroma_data")
collection = _client.get_or_create_collection("advisory_kb")


def upsert_documents(ids: list[str], texts: list[str], metadatas: list[dict]) -> None:
    collection.upsert(ids=ids, documents=texts, metadatas=metadatas)


def search(query: str, k: int = 3) -> list[dict]:
    result = collection.query(query_texts=[query], n_results=k)
    hits = []
    for doc, meta, dist in zip(
        result["documents"][0], result["metadatas"][0], result["distances"][0]
    ):
        hits.append({"text": doc, "source": meta["source"], "distance": dist})
    return hits
