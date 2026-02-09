import unittest
import numpy as np
from solution import VectorIndex

class TestVectorIndex(unittest.TestCase):
    def setUp(self):
        # Create 5 vectors of dim 2
        # V0=(1,0), V1=(0,1), V2=(-1,0), V3=(0,-1), V4=(1,1)
        data = np.array([
            [10.0, 0.0],
            [0.0, 10.0],
            [-5.0, 0.0],
            [0.0, -5.0],
            [1.0, 1.0]
        ])
        self.index = VectorIndex(data)

    def test_normalize_vectors(self):
        # BUG 1 Check: Broadcasting
        try:
            self.index.normalize_vectors()
        except ValueError as e:
            self.fail(f"Normalization crashed due to shape mismatch: {e}")
            
        # Check if length is 1.0
        norms = np.linalg.norm(self.index.vectors, axis=1)
        np.testing.assert_array_almost_equal(norms, np.ones(5), err_msg="Vectors not normalized")

    def test_analyze_quantization(self):
        # BUG 2 Check: bincount on 2D floats
        # This usually raises TypeError or ValueError
        try:
            counts = self.index.analyze_quantization_bins(n_bins=5)
        except Exception as e:
            self.fail(f"Bincount failed: {e}")
            
        self.assertTrue(isinstance(counts, np.ndarray))

    def test_get_top_k(self):
        # BUG 3 Check: Sorting order
        self.index.normalize_vectors()
        
        # Query = (1, 0). Best match should be index 0 (1,0) or index 4 (0.7, 0.7).
        # Worst match is index 2 (-1, 0).
        query = np.array([1.0, 0.0])
        
        indices = self.index.get_top_k(query, k=1)
        
        # If logic is reversed, it will return index 2 (score -1.0)
        self.assertNotEqual(indices[0], 2, "Returned the worst match (ascending sort) instead of best!")
        self.assertEqual(indices[0], 0, "Did not return the exact match")

    def test_update_batch(self):
        # BUG 4 Check: Fancy Indexing Copy
        # Try to overwrite row 0 with [99, 99]
        self.index.update_batch([0], np.array([99.0, 99.0]))
        
        # Check if it actually changed
        current_val = self.index.vectors[0]
        if current_val[0] == 10.0:
            self.fail("Update failed! Data was modified on a Copy, not In-Place.")

if __name__ == '__main__':
    unittest.main(argv=['first-arg-is-ignored'], exit=False)