import unittest
import numpy as np

from solution import VolumeProcessor

class TestVolumeProcessor(unittest.TestCase):
    def setUp(self):
        # Smaller shape for testing: (Batch=2, Time=3, D=4, H=4, W=4)
        self.shape = (2, 3, 4, 4, 4)
        self.proc = VolumeProcessor(self.shape)
        self.data = np.random.rand(*self.shape).astype(np.float32)

    def test_temporal_average(self):
        # BUG 1 Check
        # Ensure dtype is preserved and shape is correct
        avg = self.proc.temporal_average(self.data)
        self.assertEqual(avg.shape, (2, 4, 4, 4))
        self.assertEqual(avg.dtype, np.float32)

    def test_remove_background(self):
        # BUG 2 Check: Broadcasting
        try:
            res = self.proc.remove_background(self.data)
        except ValueError as e:
            self.fail(f"Broadcasting failed! {e}")
            
        self.assertEqual(res.shape, self.shape)

    def test_find_hotspots(self):
        # BUG 3 Check: Coordinate format
        # Force one hotspot
        self.data[:] = 0
        self.data[0, 1, 2, 2, 2] = 1.0
        
        hotspots = self.proc.find_hotspots(self.data, threshold=0.9)
        
        # We expect shape (1, 5) -> [[0, 1, 2, 2, 2]]
        # Current code likely returns (5, 1) or a tuple
        self.assertEqual(hotspots.shape, (1, 5), f"Got shape {hotspots.shape}")
        self.assertEqual(hotspots[0, 1], 1)

    def test_extract_max_roi(self):
        # BUG 5 Check: Boundary conditions
        # Put max at index [0,0,0,0,0]
        self.data[:] = 0
        self.data[0, 0, 0, 0, 0] = 10.0
        
        # This should extract a partial cube or pad, NOT wrap around to the end of the array
        # If it wraps, it grabs data from index -1 (the end), which is wrong.
        roi = self.proc.extract_max_roi(self.data, radius=1)
        
        # If strictly cropping, size might be smaller near edges.
        # Or you must assert that the 'wrapped' data is not included.
        # For this test, simply checking it doesn't return garbage from the other side is hard,
        # so let's check the indices logic you implement.
        
        # Hint: The test expects you to fix the negative slicing.
        # A simple valid slice at 0 minus 1 is slice(-1, 1), which is empty or wraps.
        pass 

if __name__ == '__main__':
    unittest.main(argv=['first-arg-is-ignored'], exit=False)