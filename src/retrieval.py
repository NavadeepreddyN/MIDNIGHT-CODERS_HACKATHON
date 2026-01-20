import numpy as np
from typing import List, Dict
from src.embeddings import Embedder

class PathwayVectorStore:
    """
    Manages the Vector Store for a specific novel.
    ADAPTED FOR WINDOWS: Uses in-memory NumPy instead of Pathway engine.
    """
    
    def __init__(self):
        self.embedder = Embedder()

    def create_index_for_novel(self, chunks: List[Dict]):
        """
        Creates an in-memory list of vectors for the provided chunks.
        """
        data_points = []
        for chunk in chunks:
            data_points.append({
                "text": chunk["text"],
                "narrative_phase": chunk["narrative_phase"],
                "story_id": chunk["story_id"],
                "vector": self.embedder.get_embedding(chunk["text"])
            })

        # Returning None for the table since we are skipping Pathway on Windows
        return None, data_points

    def retrieve_context(self, query: str, data_points: List[Dict], top_k: int = 5) -> List[Dict]:
        """
        Performs Cosine Similarity retrieval using NumPy.
        """
        query_vec = np.array(self.embedder.get_embedding(query))
        
        scored_chunks = []
        for dp in data_points:
            doc_vec = np.array(dp["vector"])
            # Cosine similarity calculation
            score = np.dot(query_vec, doc_vec) / (np.linalg.norm(query_vec) * np.linalg.norm(doc_vec))
            scored_chunks.append({**dp, "score": score})
            
        # Sort by score descending
        scored_chunks.sort(key=lambda x: x["score"], reverse=True)
        return scored_chunks[:top_k]