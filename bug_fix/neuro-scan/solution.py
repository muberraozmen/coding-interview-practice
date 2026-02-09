import numpy as np
import pdb

class NeuralAnalyzer:
    def __init__(self, num_neurons, seed=42):
        self.num_neurons = num_neurons
        self.rng = np.random.RandomState(seed) 
        
    def generate_weights(self, input_size):
        """
        Generates a random weight matrix of shape (input_size, num_neurons).
        """
        return self.rng.rand(input_size, self.num_neurons)

    def normalize_activations(self, activations):
        """
        Normalizes a (N_samples, N_features) matrix so each SAMPLE 
        scales from 0 to 1.
        Formula: (x - min) / (max - min)
        """
        min_vals = np.min(activations, axis=1).reshape(-1, 1)
        max_vals = np.max(activations, axis=1).reshape(-1, 1)

        return (activations - min_vals) / (max_vals - min_vals + 1e-8)

    def count_firings(self, spike_log_ids):
        """
        spike_log_ids: A list or array of neuron IDs that fired (e.g., [0, 0, 5, 2]).
        Returns array of counts where index = neuron_id.
        """
        data = np.array(spike_log_ids, dtype=int) 
        return np.bincount(data, minlength=self.num_neurons)

    def classify_neurons(self, firing_counts):
        """
        Returns a tuple: (indices_of_dead_neurons, values_of_hyperactive_neurons)
        Dead = count is 0.
        Hyperactive = count > 100.
        """
        dead_neurons = np.nonzero(np.isclose(firing_counts, 0))[0]
        
        hyperactive_vals = np.where(firing_counts > 100, firing_counts, 0) 
        
        return dead_neurons, hyperactive_vals

    def calculate_total_signal(self, activations):
        """
        Sum of all activations.
        """
        return np.sum(activations)

# analyzer = NeuralAnalyzer(num_neurons=3)

# # Test 1: Normalize activations
# data = np.array([
#     [0, 10, 20],  # Range 20
#     [5, 5, 5]     # Range 0 (Handle div/0)
# ])
# norm = analyzer.normalize_activations(data)

# # Test 2: Count firings
# log = [0.0, 1.0, 0.0, 0.0] 
# counts = analyzer.count_firings(log)

# # Test 3: Classify neurons
# dead, hyper = analyzer.classify_neurons(counts)

