import numpy as np

class SimilarityEngine:
    def __init__(self):
        pass

    def calculate_cosine_similarity(self, doc_matrix, query_vec):
        """
        doc_matrix: 2D array (N documents x D dimensions)
        query_vec: 1D array (D dimensions)
        """
        # 1. Dot Product (N documents)
        dot_products = np.sum(doc_matrix * query_vec, axis=1)

        # 2. Magnitudes (Norms)
        query_norm = np.sqrt(np.sum(query_vec ** 2))
        
        doc_norms = np.sqrt(np.sum(doc_matrix ** 2, axis=1))

        # 3. Calculate Cosine
        # BUG: Division logic: If a vector is all zeros, norm is 0. Division by zero -> NaN or Inf.
        denominator = query_norm * doc_norms + 1e-10
        
        similarities = dot_products / denominator

        return similarities

