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
        raw_list = self._flatten_data(nested_data)
        
        if not raw_list:
            return np.array([])

        signal_matrix = np.array(raw_list)

        row_means = np.mean(signal_matrix, axis=1)
        
        normalized_matrix = signal_matrix - row_means.reshape(-1, 1)

        peak_values = np.max(normalized_matrix, axis=1)
        strong_signals_indices = np.where(peak_values >= self.threshold)
        
        return normalized_matrix[strong_signals_indices]
