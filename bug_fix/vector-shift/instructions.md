# VectorShift Semantic Search Engine

- **Language:** Python 3 (NumPy)
- **Level:** Hard
- **Goal:** Fix a `VectorIndex` class that performs cosine similarity search on high-dimensional embedding vectors (e.g., from an LLM). The code crashes due to shape mismatches and silent logic errors in ranking.

## Problem Description
You are building a vector database.

## Requirements
- **Storage:** Store `(N, D)` embeddings (N vectors of dimension D).
- **Normalization:** Vectors must be unit length for cosine similarity to work efficiently (Dot Product = Cosine Similarity if normalized).
- **Quantization:** Convert float vectors to integer codes for compression (use `bincount` to analyze distribution).
- **Search:** Find the top `k` most similar vectors to a query.