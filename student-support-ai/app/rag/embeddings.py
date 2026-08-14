import math
import re
from typing import List, Dict, Tuple

def tokenize(text: str) -> List[str]:
    """Tokenizes text into lowercase alphanumeric words."""
    return re.findall(r'\b\w+\b', text.lower())

def compute_tf_idf(chunks: List[Dict[str, any]]) -> Tuple[List[Dict[str, float]], Dict[str, float]]:
    """Computes TF-IDF vectors for a list of document chunks."""
    num_docs = len(chunks)
    if num_docs == 0:
        return [], {}
    
    # Vocabulary & Document Frequencies
    doc_freqs = {}
    doc_tfs = []
    
    for chunk in chunks:
        words = tokenize(chunk["text"])
        total_words = max(len(words), 1)
        word_counts = {}
        for w in words:
            word_counts[w] = word_counts.get(w, 0) + 1
        
        # Term frequency
        tf = {w: count / total_words for w, count in word_counts.items()}
        doc_tfs.append(tf)
        
        # Unique words for IDF
        for w in word_counts.keys():
            doc_freqs[w] = doc_freqs.get(w, 0) + 1
            
    # IDF calculation
    idfs = {w: math.log((num_docs + 1) / (df + 1)) + 1.0 for w, df in doc_freqs.items()}
    
    # TF-IDF vectors
    tfidf_vectors = []
    for tf in doc_tfs:
        vector = {w: tf_val * idfs.get(w, 0.0) for w, tf_val in tf.items()}
        tfidf_vectors.append(vector)
        
    return tfidf_vectors, idfs

def cosine_similarity(vec1: Dict[str, float], vec2: Dict[str, float]) -> float:
    """Computes cosine similarity between two sparse term vectors."""
    common_keys = set(vec1.keys()).intersection(set(vec2.keys()))
    if not common_keys:
        return 0.0
    
    dot_product = sum(vec1[k] * vec2[k] for k in common_keys)
    norm1 = math.sqrt(sum(v * v for v in vec1.values()))
    norm2 = math.sqrt(sum(v * v for v in vec2.values()))
    
    if norm1 == 0.0 or norm2 == 0.0:
        return 0.0
    return dot_product / (norm1 * norm2)
