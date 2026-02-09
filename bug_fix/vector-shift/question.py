import numpy as np

class VectorIndex:
    def __init__(self, vectors):
        self.vectors = vectors
        
    def normalize_vectors(self):
        """
        L2 Normalize vectors in-place so that ||v|| = 1.
        Formula: v / ||v||
        """
        norms = np.linalg.norm(self.vectors, axis=1)
        
        self.vectors /= norms 
        
        self.vectors = np.nan_to_num(self.vectors)

    def analyze_quantization_bins(self, n_bins=10):
        """
        Analyze distribution by binning values into integers [0, n_bins).
        Returns the count of values in each bin.
        """
        min_val = np.min(self.vectors)
        max_val = np.max(self.vectors)
        
        scaled = (self.vectors - min_val) / (max_val - min_val) * n_bins

        return np.bincount(scaled)

    def get_top_k(self, query_vector, k=5):
        """
        Find indices of top k similar items.
        query_vector: (Embedding_Dim,)
        """
        q_norm = query_vector / (np.linalg.norm(query_vector) + 1e-10)
        
        scores = np.dot(self.vectors, q_norm)

        top_indices = np.argsort(scores)[:k]
        
        return top_indices

    def update_batch(self, indices, new_data):
        """
        Update a subset of vectors with new data.
        indices: list of row indices to update.
        """
        subset = self.vectors[indices]
        subset[:] = new_data