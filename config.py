import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables (API Keys)
load_dotenv()

class Config:
    # Paths
    BASE_DIR = Path(__file__).parent
    DATA_DIR = BASE_DIR / "data"
    NOVELS_DIR = DATA_DIR / "novels"
    BACKSTORIES_DIR = DATA_DIR / "backstories"
    OUTPUT_FILE = BASE_DIR / "results.csv"

    # API Keys
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

    # Model Configurations
    EMBEDDING_MODEL = "text-embedding-3-small"
    LLM_MODEL = "gpt-4o"  # Using a reasoning-capable model
    
    # Processing Parameters
    CHUNK_SIZE = 1000  # Tokens
    CHUNK_OVERLAP = 100
    TOP_K_RETRIEVAL = 10  # Number of evidence chunks to retrieve per claim
    
    # Scoring Thresholds
    CONTRADICTION_THRESHOLD = 0.7  # If contradiction score > 0.7, flag as inconsistent
    
    @staticmethod
    def validate():
        if not Config.OPENAI_API_KEY:
            raise ValueError("Missing OPENAI_API_KEY in .env file.")
        if not Config.NOVELS_DIR.exists():
            Config.NOVELS_DIR.mkdir(parents=True, exist_ok=True)
        if not Config.BACKSTORIES_DIR.exists():
            Config.BACKSTORIES_DIR.mkdir(parents=True, exist_ok=True)