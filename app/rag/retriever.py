from qdrant_client import QdrantClient, models
from sentence_transformers import SentenceTransformer

from app.rag.ingest import load_chunks


class EnterpriseRetriever:
    """In-memory Qdrant retriever. Add tenant and ACL filters before production."""

    def __init__(self):
        self.model = SentenceTransformer("all-MiniLM-L6-v2")
        self.client = QdrantClient(":memory:")
        self.collection = "documents"
        self._index()

    def _index(self):
        chunks = load_chunks()
        vectors = self.model.encode([c["text"] for c in chunks])
        self.client.create_collection(
            collection_name=self.collection,
            vectors_config=models.VectorParams(
                size=len(vectors[0]), distance=models.Distance.COSINE
            ),
        )
        self.client.upsert(
            collection_name=self.collection,
            points=[
                models.PointStruct(id=i, vector=v.tolist(), payload=c)
                for i, (v, c) in enumerate(zip(vectors, chunks))
            ],
        )

    def search(self, query: str, limit: int = 2) -> list[dict]:
        hits = self.client.query_points(
            collection_name=self.collection,
            query=self.model.encode(query).tolist(),
            limit=limit,
        ).points
        return [{**hit.payload, "score": hit.score} for hit in hits]


if __name__ == "__main__":
    for result in EnterpriseRetriever().search("How many sick leaves do I get?"):
        print(round(result["score"], 3), result["source"], result["chunk_id"])
        print(result["text"])