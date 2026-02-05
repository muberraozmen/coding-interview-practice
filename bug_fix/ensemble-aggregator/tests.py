import unittest
import numpy as np

from solution import EnsembleAggregator

class TestEnsembleAggregator(unittest.TestCase):
    def setUp(self):
        self.agg = EnsembleAggregator(num_classes=5, seed=123)

    def test_missing_classes_shape(self):
        """
        Scenario: We have 5 classes (0,1,2,3,4).
        But the input only has votes for class 0 and 1.
        np.bincount typically returns an array of size max(x)+1 = 2.
        We need it to return size 5.
        """
        preds = np.array([0, 1, 0, 1])
        weights = np.array([0.5, 0.5, 0.5, 0.5])
        
        try:
            probs, _ = self.agg.aggregate_predictions(preds, weights)
        except ValueError as e:
            self.fail(f"Crash due to shape mismatch: {e}")
            
        self.assertEqual(len(probs), 5, "Output probability vector must match num_classes length")

    def test_active_indices_format(self):
        """
        Scenario: Check if active_indices is a clean numpy array or list, 
        not a raw tuple from np.nonzero.
        """
        preds = np.array([2, 2, 2])
        weights = np.array([1.0, 1.0, 1.0])
        
        probs, active = self.agg.aggregate_predictions(preds, weights)
        
        # np.nonzero returns (arr,), checking if we handle that
        self.assertIsInstance(active, (np.ndarray, list), "Active indices should be an array/list, not a tuple")
        # Class 2 should be active
        # We need to handle the fact that we added noise, so technically ALL might be active 
        # if we added noise to the zero-entries. 
        # But logically, the 'active' check was done on weighted_counts BEFORE noise?
        # Let's look at the code... active check is done on weighted_counts.
        self.assertTrue(2 in active, "Class 2 should be in active indices")

    def test_floating_point_safety(self):
        """
        Scenario: Weights are very small. Total sum might be close to zero but not exactly zero.
        """
        preds = np.array([0, 1])
        weights = np.array([1e-9, 1e-9])
        
        probs, _ = self.agg.aggregate_predictions(preds, weights)
        
        # Sum should be 1.0
        self.assertAlmostEqual(np.sum(probs), 1.0, places=5)

if __name__ == '__main__':
    unittest.main()