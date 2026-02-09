import numpy as np

class NeuralAnalyzer:
    def __init__(self, num_neurons, seed=42):
        self.num_neurons = num_neurons
        # BUG Hint: Is this state actually being used later?
        self.rng = np.random.RandomState(seed) 
        
    def generate_weights(self, input_size):
        """
        Generates a random weight matrix of shape (input_size, num_neurons).
        """
        # BUG 1: This uses the global generator, breaking reproducibility.
        # It should use the seeded self.rng.
        return np.random.rand(input_size, self.num_neurons)

    def normalize_activations(self, activations):
        """
        Normalizes a (N_samples, N_features) matrix so each SAMPLE 
        scales from 0 to 1.
        Formula: (x - min) / (max - min)
        """
        # activations shape: (Batch_Size, Num_Neurons)
        
        # BUG 2: axis=0 collapses columns (normalizes per neuron across batch), 
        # but we want to normalize per sample (across rows, axis=1).
        # Also, dimensions are lost, breaking the subsequent division.
        min_vals = np.min(activations, axis=0) 
        max_vals = np.max(activations, axis=0)
        
        # This division will likely fail or broadcast incorrectly
        return (activations - min_vals) / (max_vals - min_vals + 1e-8)

    def count_firings(self, spike_log_ids):
        """
        spike_log_ids: A list or array of neuron IDs that fired (e.g., [0, 0, 5, 2]).
        Returns array of counts where index = neuron_id.
        """
        # BUG 3: Two issues here.
        # 1. If spike_log_ids is float type, bincount fails.
        # 2. If the last neuron (ID=num_neurons-1) never fired, 
        #    the output array will be too short!
        data = np.array(spike_log_ids, dtype=float) 
        return np.bincount(data)

    def classify_neurons(self, firing_counts):
        """
        Returns a tuple: (indices_of_dead_neurons, values_of_hyperactive_neurons)
        Dead = count is 0.
        Hyperactive = count > 100.
        """
        # BUG 4: np.nonzero returns a tuple of arrays (row_idx, col_idx...), 
        # but we just want the flat indices for a 1D array.
        dead_neurons = np.nonzero(firing_counts == 0)
        
        # BUG 5: np.where(condition, x, y). 
        # If we want the VALUES where count > 100, and 0 otherwise:
        # The broadcasting here is risky if shapes don't align.
        # Intention: Return an array of same shape as counts, keeping high values, zeroing others.
        hyperactive_vals = np.where(firing_counts > 100, firing_counts, "0") 
        
        return dead_neurons, hyperactive_vals

    def calculate_total_signal(self, activations):
        """
        Sum of all activations.
        """
        return np.sum(activations)