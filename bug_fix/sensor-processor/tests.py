import unittest
import numpy as np
from collections import namedtuple
from solution import *


# Paste the SensorProcessor class and SensorReading namedtuple here if running locally
# from solution import SensorProcessor, SensorReading

class TestSensorProcessor(unittest.TestCase):
    def setUp(self):
        self.processor = SensorProcessor(threshold=2.0)
        
        # Create some dummy data
        # Signal A: [10, 20, 30] -> Mean is 20. Normalized: [-10, 0, 10]
        # Signal B: [5, 5, 5]    -> Mean is 5.  Normalized: [0, 0, 0]
        self.r1 = SensorReading(id=1, values=[10, 20, 30])
        self.r2 = SensorReading(id=2, values=[5, 5, 5])
        
        # Nested structure to test recursion
        self.nested_data = [self.r1, [self.r2]]

    def test_normalization_logic(self):
        """
        Tests if the mean is correctly subtracted from each row.
        """
        result = self.processor.process_signals(self.nested_data)
        
        # Signal 1: [10, 20, 30] - 20 = [-10, 0, 10]. Max is 10.
        # Signal 2: [5, 5, 5] - 5 = [0, 0, 0]. Max is 0.
        # Threshold is 2.0, so Signal 2 should be filtered out. 
        # Result should only contain Signal 1.
        
        expected_shape = (1, 3) # One signal remains, length 3
        self.assertEqual(result.shape, expected_shape, "Shape mismatch: Did filtering work?")
        
        expected_values = np.array([-10, 0, 10])
        np.testing.assert_array_equal(result[0], expected_values, "Values mismatch: Normalization failed.")

    def test_broadcasting_error(self):
        """
        This test specifically triggers the broadcasting shape mismatch.
        """
        # Create a matrix where N != M to ensure broadcasting fails if dimensions aren't aligned.
        # 2 Signals, 4 Time steps.
        # Shape (2, 4). Mean Shape (2,). 
        # NumPy cannot broadcast (2,4) and (2,) directly.
        r_long = SensorReading(id=3, values=[1, 2, 3, 4]) 
        r_long2 = SensorReading(id=4, values=[10, 20, 30, 40])
        
        data = [r_long, r_long2]
        
        try:
            self.processor.process_signals(data)
        except ValueError as e:
            self.fail(f"Broadcasting error raised: {e}")

if __name__ == '__main__':
    unittest.main()