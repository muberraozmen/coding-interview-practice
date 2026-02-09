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
        scans = scans - global_mean
        voxel_mean = np.expand_dims(np.mean(scans, axis=0), axis=0)
        return scans - voxel_mean

    def find_hotspots(self, scans, threshold=0.9):
        """
        Input: 5D array.
        Goal: Return a list of coordinates (b, t, d, h, w) where value > threshold.
        """
        coords = np.where(scans > threshold)
        coords = np.array(coords).transpose()
        return coords

    def extract_max_roi(self, scans, radius=2):
        """
        Input: 5D array.
        Goal: Find the single max value in the entire batch.
        Extract a window of +/- radius around that point in (D, H, W).
        """
        
        flat_idx = np.argmax(scans)
        b, t, d, h, w = np.unravel_index(flat_idx, scans.shape)
        
        B, T, D, H, W = scans.shape

        d_start = max(0, d - radius)
        d_end   = min(D, d + radius+1)

        h_start = max(0, h - radius)
        h_end   = min(H, h + radius +1)

        w_start = max(0, w - radius)
        w_end   = min(W, w + radius +1)

        roi = scans[b, t, d_start:d_end, h_start:h_end, w_start:w_end]
        
        return roi
