import tiktoken
from typing import List, Dict

class TextChunker:
    """
    Splits long narratives into semantically useful chunks while preserving 
    narrative position (start, middle, end) to aid causal reasoning.
    """
    
    def __init__(self, model_name: str = "gpt-4"):
        self.tokenizer = tiktoken.encoding_for_model(model_name)

    def chunk_text(self, text: str, story_id: str, chunk_size: int = 1000, overlap: int = 100) -> List[Dict]:
        """
        Splits text into overlapping chunks with metadata.
        """
        tokens = self.tokenizer.encode(text)
        total_tokens = len(tokens)
        chunks = []
        
        for i in range(0, total_tokens, chunk_size - overlap):
            chunk_tokens = tokens[i : i + chunk_size]
            chunk_text = self.tokenizer.decode(chunk_tokens)
            
            # Determine narrative position (normalized 0.0 to 1.0)
            position_pct = i / total_tokens
            if position_pct < 0.33:
                narrative_phase = "SETUP"
            elif position_pct < 0.66:
                narrative_phase = "CONFLICT"
            else:
                narrative_phase = "RESOLUTION"

            chunks.append({
                "text": chunk_text,
                "story_id": story_id,
                "chunk_index": i,
                "narrative_phase": narrative_phase,
                "metadata": {
                    "source": story_id,
                    "position": position_pct
                }
            })
            
        return chunks