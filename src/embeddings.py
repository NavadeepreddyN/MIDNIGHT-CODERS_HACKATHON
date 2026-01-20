from sentence_transformers import SentenceTransformer

class Embedder:
    def __init__(self):
        print("⏳ Loading free local model (all-MiniLM-L6-v2)...")
        # Downloads the model once (approx 80MB) and loads it into memory
        self.model = SentenceTransformer('all-MiniLM-L6-v2')
        print("✅ Free model loaded successfully!")

    def get_embedding(self, text):
        # Generates the embedding locally on your CPU
        # .tolist() converts the numpy array to a standard Python list
        return self.model.encode(text).tolist()