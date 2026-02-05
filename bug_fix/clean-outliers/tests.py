import unittest
import numpy as np
from solution import clean_outliers

class TestCleaner(unittest.TestCase):
    def test_logic_error(self):
        """
        This test will crash immediately due to the 'and' keyword usage.
        """
        raw = np.array([10.0, 12.0, 1000.0, np.nan, 8.0, 11.0, 6.0, 13.0])
        # Mean approx 10 (ignoring 1000). 1000 is outlier. Nan is Nan.
        
        try:
            cleaned = clean_outliers(raw)
        except ValueError as e:
            self.fail(f"Crash using 'and' on arrays: {e}")
            
        self.assertFalse(np.isnan(cleaned).any(), "NaNs should be removed")
        self.assertTrue(1000.0 not in cleaned, "Outlier 1000 should be removed")

if __name__ == '__main__':
    unittest.main()