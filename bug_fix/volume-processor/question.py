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
        # BUG 1: We want to average over Time (axis 1).
        # Does `mean` automatically keep the batch dimension intact?
        # If scans is float16 (common in medical), this might overflow during sum.
        return np.mean(scans, axis=1, dtype=np.float32)

    def remove_background(self, scans):
        """
        Input: 5D array.
        Goal: Subtract the global mean of the ENTIRE dataset from every voxel.
        Then, subtract the mean of each specific voxel across the Batch.
        """
        # Global mean is a scalar
        global_mean = np.mean(scans)
        scans -= global_mean

        # Voxel-wise mean across Batch (axis 0).
        # We want to subtract this "average brain" from every sample in the batch.
        # Shape of voxel_mean will be (Time, Depth, Height, Width).
        voxel_mean = np.mean(scans, axis=0) 
        
        # BUG 2: Broadcasting Error.
        # Scans: (B, T, D, H, W)
        # Voxel_Mean: (T, D, H, W)
        # Can NumPy broadcast (T, D, H, W) into (B, T, D, H, W) from the right?
        # Or does it align (W) with (W), (H) with (H)... leaving (B) mismatched?
        return scans - voxel_mean

    def find_hotspots(self, scans, threshold=0.9):
        """
        Input: 5D array.
        Goal: Return a list of coordinates (b, t, d, h, w) where value > threshold.
        """
        # BUG 3: `np.where` on a 5D array returns a tuple of 5 arrays.
        # We want to stack them into a shape (N_hotspots, 5).
        # np.hstack won't work easily on a tuple of 1D arrays.
        coords = np.where(scans > threshold)
        
        # This creates a shape (5, N_hotspots) instead of (N_hotspots, 5)
        # and likely fails if coords is a tuple.
        return np.array(coords)

    def extract_max_roi(self, scans, radius=2):
        """
        Input: 5D array.
        Goal: Find the single max value in the entire batch.
        Extract a window of +/- radius around that point in (D, H, W).
        """
        # Flatten to find linear index of max
        flat_idx = np.argmax(scans)
        
        # BUG 4: `unravel_index` requires the shape to convert flat -> tuple.
        # But wait, did we handle the fact that argmax flattens by default?
        b, t, d, h, w = np.unravel_index(flat_idx, scans.shape)
        
        # BUG 5: Slicing with negative indices.
        # If d-radius is negative (e.g., max is at edge), 
        # Python wraps around to the end of the array! 
        # Medical ROIs should NOT wrap around; they should clip or pad.
        # We want strict cropping.
        roi = scans[b, t, d-radius:d+radius, h-radius:h+radius, w-radius:w+radius]
        return roi