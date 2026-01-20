# Kharagpur Data Science Hackathon 2026 - Track A Submission

## Project: Pathway-Based Narrative Consistency Checker

### Overview
This system determines whether a hypothetical backstory is consistent with a long-form novel. It leverages the **Pathway framework** for data structuring and a RAG (Retrieval-Augmented Generation) pipeline to detect causal contradictions.

### Key Features
1.  **Intelligent Chunking**: Splits novels into `SETUP`, `CONFLICT`, and `RESOLUTION` phases to aid causal reasoning.
2.  **Atomic Claim Extraction**: Decomposes backstories into testable claims.
3.  **Pathway Integration**: Uses Pathway concepts for data ingestion and vector handling.
4.  **Causal verification**: Uses GPT-4o to check specific claims against retrieved text segments.

### Directory Structure
- `data/novels/`: Input novels.
- `data/backstories/`: Input backstories.
- `src/`: Core logic modules.
- `results.csv`: Final output.

### How to Run
1.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```
2.  **Setup Environment**:
    Create a `.env` file in the root directory:
    ```
    OPENAI_API_KEY=sk-your-key-here
    ```
3.  **Place Data**:
    Ensure your `.txt` files are in `data/novels` and `data/backstories`.
4.  **Execute**:
    ```bash
    python main.py
    ```

### Design Decisions
- **Why RAG?** Full novels exceed context windows. Retrieval allows us to verify specific claims against relevant evidence.
- **Why Pathway?** Pathway provides a robust schema for handling unstructured text data, essential for scaling this to real-time streams (though used in batch mode here).
- **Decision Logic**: The system defaults to "Consistent" (1) unless explicit, high-confidence contradictions are found in the text.