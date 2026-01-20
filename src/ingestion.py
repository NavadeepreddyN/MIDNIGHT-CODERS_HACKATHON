import os
from pathlib import Path
from typing import List, Tuple

class DataLoader:
    """
    Handles loading of raw text files from the data directories.
    """
    
    @staticmethod
    def load_pairs(novels_dir: Path, backstories_dir: Path) -> List[Tuple[str, str, str]]:
        """
        Returns a list of tuples: (story_id, novel_text, backstory_text).
        Matches files by filename (e.g., '1.txt' in novels matches '1.txt' in backstories).
        """
        pairs = []
        
        # List all novel files
        novel_files = list(novels_dir.glob("*.txt"))
        
        for novel_path in novel_files:
            story_id = novel_path.stem
            backstory_path = backstories_dir / f"{story_id}.txt"
            
            if backstory_path.exists():
                with open(novel_path, 'r', encoding='utf-8', errors='replace') as nf:
                    novel_text = nf.read()
                with open(backstory_path, 'r', encoding='utf-8', errors='replace') as bf:
                    backstory_text = bf.read()
                    
                pairs.append((story_id, novel_text, backstory_text))
            else:
                print(f"[WARN] Backstory not found for novel: {story_id}")
                
        return pairs