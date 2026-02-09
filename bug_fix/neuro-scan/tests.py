import unittest
import numpy as np
from solution import NeuralAnalyzer


class TestNeuralAnalyzer(unittest.TestCase):
    def setUp(self):
        self.analyzer = NeuralAnalyzer(num_neurons=5, seed=1337)

    def test_reproducibility(self):
        # BUG 1 Check: Weights should be identical for same seed
        a1 = NeuralAnalyzer(5, seed=123)
        w1 = a1.generate_weights(3)
        
        a2 = NeuralAnalyzer(5, seed=123)
        w2 = a2.generate_weights(3)
        
        np.testing.assert_array_almost_equal(w1, w2, err_msg="Random state not used!")

    def test_normalize_activations(self):
        # BUG 2 Check: Normalize along axis 1 (rows)
        data = np.array([
            [0, 10, 20],  # Range 20
            [5, 5, 5]     # Range 0 (Handle div/0)
        ])
        # We assume Num_Neurons=3 for this specific data test
        analyzer = NeuralAnalyzer(num_neurons=3)
        norm = analyzer.normalize_activations(data)
        
        self.assertEqual(norm.shape, (2, 3), "Shape mismatch in normalization")
        self.assertAlmostEqual(norm[0, 2], 1.0, msg="Max value should scale to 1.0")

    def test_count_firings(self):
        # BUG 3 Check: bincount length and type safety
        # IDs: 0, 1, 0. Neuron 2, 3, 4 never fired.
        # Expected counts: [2, 1, 0, 0, 0] (length must be 5)
        log = [0, 1, 0] 
        counts = self.analyzer.count_firings(log)
        
        self.assertEqual(len(counts), 5, "Counts array is too short! Missing inactive neurons.")
        self.assertEqual(counts[4], 0)
        self.assertEqual(counts[0], 2)

    def test_classify_neurons(self):
        # BUG 4 & 5 Check
        counts = np.array([0, 150, 0, 50, 200])
        dead, hyper = self.analyzer.classify_neurons(counts)
        
        # Check Dead (np.nonzero issue)
        self.assertTrue(isinstance(dead, np.ndarray), "np.nonzero returning tuple, expected array")
        self.assertEqual(list(dead), [0, 2])
        
        # Check Hyperactive (np.where type issue)
        self.assertEqual(hyper.dtype.kind, 'i', "Hyperactive array became strings!")
        self.assertEqual(hyper[1], 150)
        self.assertEqual(hyper[0], 0)

if __name__ == '__main__':
    unittest.main(argv=['first-arg-is-ignored'], exit=False)