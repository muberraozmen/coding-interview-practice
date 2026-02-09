import numpy as np

class VolumeProcessor:
    def __init__(self, target_shape=(10, 5, 32, 32, 32)):
        self.shape = target_shape

    def temporal_average(self, scans):
        """
        Input: 5D array (Batch, Time, Depth, Height, Width)
        Goal: Collapse the 'Time' dimension by averaging it.
        Output Shape: (Batch, Depth, Height, Width)
        """
        return np.mean(scans, axis=1, dtype=np.float32)

    def remove_background(self, scans):
        """
        Input: 5D array.
        Goal: Subtract the global mean of the ENTIRE dataset from every voxel.
        Then, subtract the mean of each specific voxel across the Batch.
        """
        global_mean = np.mean(scans)
        scans -= global_mean
        voxel_mean = np.mean(scans, axis=0) 
        return scans - voxel_mean

    def find_hotspots(self, scans, threshold=0.9):
        """
        Input: 5D array.
        Goal: Return a list of coordinates (b, t, d, h, w) where value > threshold.
        """
        coords = np.where(scans > threshold)
        return np.array(coords)

    def extract_max_roi(self, scans, radius=2):
        """
        Input: 5D array.
        Goal: Find the single max value in the entire batch.
        Extract a window of +/- radius around that point in (D, H, W).
        """
        flat_idx = np.argmax(scans)
        b, t, d, h, w = np.unravel_index(flat_idx, scans.shape)
        roi = scans[b, t, d-radius:d+radius, h-radius:h+radius, w-radius:w+radius]
        return roi