from transformers import pipeline

class LLM_Engine:
    def __init__(self):
        print("⏳ Loading free local AI (google/flan-t5-large)... This downloads ~3GB once.")
        # This loads the free model. It runs entirely on your CPU.
        self.pipe = pipeline("text2text-generation", model="google/flan-t5-large", max_length=512)
        print("✅ Free AI model loaded!")

    def generate(self, prompt):
        try:
            # Send prompt to the free local model
            output = self.pipe(prompt, do_sample=False)
            return output[0]['generated_text']
        except Exception as e:
            print(f"❌ Error in LLM: {e}")
            return "Error"