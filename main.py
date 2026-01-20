import os
import pandas as pd
from tqdm import tqdm
from config import Config
from src.ingestion import DataLoader
from src.chunking import TextChunker
from src.retrieval import PathwayVectorStore
from src.reasoning import ReasoningEngine
from src.decision import DecisionMaker
from reasoning_engine import ReasoningEngine

def run_pipeline():
    # 1. Validation  
    try:
        Config.validate()
    except Exception as e:
        print(f"Configuration Error: {e}")
        return

    # 2. Initialize Components
    chunker = TextChunker()
    vector_store = PathwayVectorStore()
    reasoner = ReasoningEngine()
    
    # 3. Load Data
    print("Loading Data...")
    pairs = DataLoader.load_pairs(Config.NOVELS_DIR, Config.BACKSTORIES_DIR)
    
    results = []

    print(f"Found {len(pairs)} story pairs to process.")
    
    # 4. Process each Story
    for story_id, novel_text, backstory_text in tqdm(pairs, desc="Processing Stories"):
        
        # Step A: Chunking
        chunks = chunker.chunk_text(novel_text, story_id, chunk_size=Config.CHUNK_SIZE)
        
        # Step B: Indexing (Simulated Pathway Index for this novel)
        _, data_points = vector_store.create_index_for_novel(chunks)
        
        # Step C: Reasoning
        # 1. Decompose backstory into claims
        claims = reasoner.extract_claims(backstory_text)
        
        verifications = []
        for claim in claims:
            # 2. Retrieve evidence
            evidence = vector_store.retrieve_context(claim, data_points, top_k=Config.TOP_K_RETRIEVAL)
            
            # 3. Verify
            result = reasoner.verify_claim(claim, evidence)
            verifications.append(result)
            
        # Step D: Final Decision
        prediction, rationale = DecisionMaker.aggregate(verifications)
        
        results.append({
            "story_id": story_id,
            "prediction": prediction,
            "rationale": rationale
        })
        
        print(f"Story {story_id}: Pred={prediction} | {rationale[:50]}...")

    # 5. Save Results
    df = pd.DataFrame(results)
    df.to_csv(Config.OUTPUT_FILE, index=False)
    print(f"\nPipeline Complete. Results saved to {Config.OUTPUT_FILE}")

if __name__ == "__main__":
    run_pipeline()