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

        weighted_counts = np.bincount(predictions, weights=weights)

        active_indices = np.nonzero(weighted_counts > 0)

        jitter = self.rng.uniform(0, 1e-5, size=self.num_classes)
        
        scores = weighted_counts + jitter
        
        total_score = np.sum(scores)

        if total_score == 0.0:
            return np.zeros(self.num_classes)

        probs = scores / total_score
        
        return probs, active_indices