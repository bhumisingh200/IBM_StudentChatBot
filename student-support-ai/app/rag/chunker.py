from typing import List, Dict

def split_text_into_chunks(text: str, chunk_size: int = 500, overlap: int = 50) -> List[Dict[str, any]]:
    """
    Splits raw text into overlapping chunks with chunk IDs and metadata.
    """
    if not text:
        return []
    
    chunks = []
    start = 0
    text_length = len(text)
    chunk_index = 0

    while start < text_length:
        end = min(start + chunk_size, text_length)
        chunk_text = text[start:end]
        
        chunks.append({
            "id": chunk_index,
            "text": chunk_text,
            "char_start": start,
            "char_end": end
        })
        
        chunk_index += 1
        start += (chunk_size - overlap)
        if start >= text_length:
            break

    return chunks
