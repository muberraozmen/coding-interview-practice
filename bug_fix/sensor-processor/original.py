import numpy as np
from collections import namedtuple

SensorReading = namedtuple('SensorReading', ['id', 'values'])

class SensorProcessor:
    def __init__(self, threshold=0.0):
        self.threshold = threshold

    def _flatten_data(self, nested_data):
        flattened = []
        for item in nested_data:
            if isinstance(item, list):
                flattened.extend(self._flatten_data(item))
            elif isinstance(item, SensorReading):
                flattened.append(item.values)
        return flattened

    def process_signals(self, nested_data):
        raw_list = self._flatten_data(nested_data)
        
        if not raw_list:
            return np.array([])

        signal_matrix = np.array(raw_list)

        row_means = np.mean(signal_matrix, axis=1)
        
        normalized_matrix = signal_matrix - row_means 

        peak_values = np.max(normalized_matrix, axis=1)
        strong_signals_indices = np.where(peak_values >= self.threshold)
        
        return normalized_matrix[strong_signals_indices]