from src.llm import LLM_Engine

class ClaimExtractor:
    def __init__(self):
        # Initialize the free brain we created in Step 2
        self.llm = LLM_Engine()

    def extract_claims(self, text):
        # Prompt designed for the free model
        prompt = f"Extract the main factual events from this text: {text}"
        return self.llm.generate(prompt)

    def verify_claim(self, claim, evidence):
        # Prompt designed for the free model
        prompt = f"Evidence: {evidence}\nClaim: {claim}\nDoes the evidence support the claim? Answer Yes or No."
        return self.llm.generate(prompt)