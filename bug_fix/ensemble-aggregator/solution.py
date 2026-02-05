import numpy as np

class EnsembleAggregator:
    def __init__(self, num_classes, seed=42):
        self.num_classes = num_classes
        self.rng = np.random.RandomState(seed)

    def aggregate_predictions(self, predictions, weights):
        """
        predictions: 1D array of integers (class IDs)
        weights: 1D array of floats (confidence scores)
        """
        
        # BUG: np.bincount behavior
        # Goal: Sum the weights for each class ID.
        # Issue: If the input 'predictions' doesn't contain the highest class ID,
        # bincount truncates the output. We expect a fixed size of self.num_classes.
        weighted_counts = np.bincount(predictions, weights=weights, minlength=self.num_classes)

        # BUG: np.nonzero tuple return
        # Goal: Get indices of classes that have a score > 0 (meaning they got votes)
        # np.nonzero returns a TUPLE of arrays, e.g., (array([0, 1]), )
        # Using it directly in boolean logic or indexing often fails if not unpacked.
        active_indices = np.nonzero(weighted_counts)[0]
        
        jitter = self.rng.uniform(0, 1e-5, size=self.num_classes)

        scores = weighted_counts + jitter

        total_score = np.sum(scores)
        
        # BUG: Safety check for divide by zero using strict float equality
        if total_score < 1e-10:
            return np.zeros(self.num_classes)

        probs = scores / total_score
        
        return probs, active_indices

# agg = EnsembleAggregator(num_classes=5, seed=123)
# preds = np.array([0, 1, 0, 1])
# weights = np.array([0.5, 0.5, 0.5, 0.5])
# probs, _ = agg.aggregate_predictions(preds, weights)