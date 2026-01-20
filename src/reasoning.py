import torch
from transformers import pipeline

class ReasoningEngine:
    def __init__(self):
        # Check if NVIDIA GPU is available
        self.device = 0 if torch.cuda.is_available() else -1
        device_name = "GPU (Fast 🚀)" if self.device == 0 else "CPU (Slow 🐢)"
        
        print(f"⏳ Loading Reasoning Engine on {device_name}...")
        
        # Load model with GPU support if available
        self.pipe = pipeline(
            "text2text-generation", 
            model="google/flan-t5-large", 
            max_length=512,
            device=self.device,
            model_kwargs={"torch_dtype": torch.float16} if self.device == 0 else {}
        )
        print("✅ Reasoning Engine Ready!")

    def analyze(self, text):
        prompt = f"Analyze and extract key logic: {text}"
        try:
            # batch_size=1 helps prevent memory crashes on large loops
            return self.pipe(prompt, batch_size=1)[0]['generated_text']
        except Exception as e:
            print(f"⚠️ Error: {e}")
            return "Error analyzing text"

    def verify(self, claim, evidence):
        prompt = f"Premise: {evidence}\nHypothesis: {claim}\nDoes the premise support the hypothesis? Answer Yes or No."
        try:
            return self.pipe(prompt, batch_size=1)[0]['generated_text']
        except Exception as e:
            return "Indeterminate"