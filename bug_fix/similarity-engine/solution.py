import numpy as np

class SimilarityEngine:
    def __init__(self):
        pass

    def calculate_cosine_similarity(self, doc_matrix, query_vec):
        """
        doc_matrix: 2D array (N documents x D dimensions)
        query_vec: 1D array (D dimensions)
        """
        dot_products = np.sum(doc_matrix * query_vec, axis=1)

        query_norm = np.sqrt(np.sum(query_vec ** 2))
        
        doc_norms = np.sqrt(np.sum(doc_matrix ** 2, axis=1))

        denominator = query_norm * doc_norms + 1e-10
        
        similarities = dot_products / denominator

        return similarities

