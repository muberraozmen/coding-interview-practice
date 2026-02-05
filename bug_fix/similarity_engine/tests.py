import unittest
import numpy as np
from solution import SimilarityEngine

class TestSimilarity(unittest.TestCase):
    def setUp(self):
        self.engine = SimilarityEngine()

    def test_zero_vector_handling(self):
        """
        Tricky: One document is purely zeros. 
        Norm is 0. Division by zero should NOT crash or return NaN.
        It should ideally return 0.0 similarity.
        """
        docs = np.array([
            [1.0, 1.0], 
            [0.0, 0.0]  # The problematic vector
        ])
        query = np.array([1.0, 1.0])
        
        # This will likely produce [1.0, NaN] or raise a RuntimeWarning
        result = self.engine.calculate_cosine_similarity(docs, query)
        
        # Check for NaNs
        self.assertFalse(np.isnan(result).any(), "Found NaNs! Division by zero not handled.")
        self.assertEqual(result[1], 0.0, "Similarity with zero-vector should be 0.0")

    def test_tiny_negative_variance(self):
        """
        Super Tricky: Floating point arithmetic sometimes results in 
        numbers slightly below zero (e.g., -1e-17) before a sqrt.
        Though less likely in simple norm, it happens in Pearson correlation.
        
        Let's test very small numbers to see if denominator safety works.
        """
        docs = np.array([[1e-9, 1e-9]])
        query = np.array([0.0, 0.0]) # Zero query
        
        result = self.engine.calculate_cosine_similarity(docs, query)
        self.assertEqual(result[0], 0.0)

if __name__ == '__main__':
    unittest.main()