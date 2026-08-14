from typing import List, Dict
from app.rag.embeddings import tokenize, compute_tf_idf, cosine_similarity

class RAGRetriever:
    """In-memory Vector Search & RAG Document Store."""
    def __init__(self):
        self.documents: Dict[str, List[Dict[str, any]]] = {}
        self.vectors: Dict[str, List[Dict[str, float]]] = {}
        self.idfs: Dict[str, Dict[str, float]] = {}

    def index_document(self, doc_id: str, chunks: List[Dict[str, any]]):
        """Indexes document chunks into sparse TF-IDF vectors."""
        self.documents[doc_id] = chunks
        vectors, idfs = compute_tf_idf(chunks)
        self.vectors[doc_id] = vectors
        self.idfs[doc_id] = idfs

    def retrieve_relevant_chunks(self, doc_id: str, query: str, top_k: int = 3) -> List[Dict[str, any]]:
        """Retrieves top-K most relevant chunks for a user query."""
        if doc_id not in self.documents or not self.documents[doc_id]:
            return []
        
        chunks = self.documents[doc_id]
        vectors = self.vectors[doc_id]
        idfs = self.idfs[doc_id]
        
        # Build query vector
        query_words = tokenize(query)
        if not query_words:
            return chunks[:top_k]
            
        total_q_words = len(query_words)
        q_counts = {}
        for w in query_words:
            q_counts[w] = q_counts.get(w, 0) + 1
            
        query_vec = {w: (cnt / total_q_words) * idfs.get(w, 1.0) for w, cnt in q_counts.items()}
        
        # Calculate similarity scores
        scored_chunks = []
        for idx, chunk in enumerate(chunks):
            chunk_vec = vectors[idx]
            sim = cosine_similarity(query_vec, chunk_vec)
            scored_chunks.append({
                "score": sim,
                "text": chunk["text"],
                "id": chunk["id"]
            })
            
        # Sort descending by similarity
        scored_chunks.sort(key=lambda x: x["score"], reverse=True)
        return scored_chunks[:top_k]

rag_retriever = RAGRetriever()
