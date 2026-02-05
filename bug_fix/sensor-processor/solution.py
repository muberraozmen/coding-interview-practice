import numpy as np
from collections import namedtuple

# Data structure provided by the system
SensorReading = namedtuple('SensorReading', ['id', 'values'])

class SensorProcessor:
    def __init__(self, threshold=0.0):
        self.threshold = threshold

    def _flatten_data(self, nested_data):
        """
        Recursively flattens a nested list of SensorReading objects.
        Returns a list of 'values' lists.
        """
        flattened = []
        for item in nested_data:
            if isinstance(item, list):
                flattened.extend(self._flatten_data(item))
            elif isinstance(item, SensorReading):
                flattened.append(item.values)
        return flattened

    def process_signals(self, nested_data):
        """
        1. Flattens data.
        2. Converts to Numpy Array.
        3. Subtracts the mean of each signal from itself (Row-wise normalization).
        4. Filters out weak signals.
        """
        # Step 1: Flatten
        raw_list = self._flatten_data(nested_data)
        
        if not raw_list:
            return np.array([])

        # Step 2: Convert to 2D Array (N signals x M time steps)
        # Assumption: All readings have the same length
        signal_matrix = np.array(raw_list)

        # Step 3: Normalize (Subtract Mean)
        # We want to calculate the mean of each row (axis=1) and subtract it from the row.
        row_means = np.mean(signal_matrix, axis=1)
        
        # --- FIXED BUG ---
        # Attempting to broadcast (N, M) - (N,)
        normalized_matrix = signal_matrix - np.broadcast_to(row_means.reshape(-1, 1), signal_matrix.shape)

        # Step 4: Filter weak signals (Max value < threshold)
        # usage of np.max and np.where as requested by the prompt requirements
        peak_values = np.max(normalized_matrix, axis=1)
        strong_signals_indices = np.where(peak_values >= self.threshold)
        
        return normalized_matrix[strong_signals_indices]
