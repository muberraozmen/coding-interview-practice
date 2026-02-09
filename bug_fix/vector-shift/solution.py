import numpy as np
import pdb

class VectorIndex:
    def __init__(self, vectors):
        self.vectors = vectors
        
    def normalize_vectors(self):
        """
        L2 Normalize vectors in-place so that ||v|| = 1.
        Formula: v / ||v||
        """
        norms = np.linalg.norm(self.vectors, axis=1, keepdims=True)

        self.vectors = (self.vectors + 1e-10) / norms 
        
        self.vectors = np.nan_to_num(self.vectors)

    def analyze_quantization_bins_temp(self, n_bins=10):
        """
        Analyze distribution by binning values into integers [0, n_bins).
        Returns the count of values in each bin.
        """
        flat_vectors = self.vectors.ravel()
        
        min_val = np.min(flat_vectors)
        max_val = np.max(flat_vectors)

        bins = np.linspace(min_val, max_val, n_bins + 1)[1:-1] # get the inner edges
        
        digit_vectors = np.digitize(flat_vectors, bins)
        
        return np.bincount(digit_vectors, minlength=n_bins)

    def analyze_quantization_bins(self, n_bins=10):
        """
        Analyze distribution by binning values into integers [0, n_bins).
        Returns the count of values in each bin.
        """
        data = self.vectors.ravel() 
        
        min_val = np.min(data)
        max_val = np.max(data)
        
        if max_val == min_val:
            counts = np.zeros(n_bins, dtype=int)
            counts[0] = len(data)
            return counts

        scaled = (data - min_val) / (max_val - min_val) * n_bins
        
        scaled = np.clip(scaled, 0, n_bins - 1)
        
        indices = scaled.astype(int)
        
        return np.bincount(indices, minlength=n_bins)

    def get_top_k(self, query_vector, k=5):
        """
        Find indices of top k similar items.
        query_vector: (Embedding_Dim,)
        """
        q_norm = query_vector / (np.linalg.norm(query_vector) + 1e-10)

        scores = np.dot(self.vectors, q_norm)

        top_indices = np.argsort(scores)[-k:]
        
        return top_indices

    def update_batch(self, indices, new_data):
        """
        Update a subset of vectors with new data.
        indices: list of row indices to update.
        """
        self.vectors[indices] = new_data
