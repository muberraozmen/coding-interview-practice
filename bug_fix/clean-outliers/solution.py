import numpy as np

def clean_outliers(data):
    """
    data: 1D numpy array of floats, potentially containing NaNs.
    """
    # Calculate stats ignoring NaNs initially
    mean = np.nanmean(data)
    std = np.nanstd(data)
    
    limit_low = mean - 2 * std
    limit_high = mean + 2 * std

    # This creates boolean arrays
    is_valid_low = data > limit_low
    is_valid_high = data < limit_high
    is_not_nan = ~np.isnan(data)

    # BUG: The "Truth Value" Error
    # Attempting to use Python's 'and' keyword on arrays
    # This throws: ValueError: The truth value of an array with more than one element is ambiguous.
    mask = is_valid_low & is_valid_high & is_not_nan
    
    return data[mask]

raw = np.array([10.0, 12.0, 1000.0, np.nan, 8.0])
cleaned = clean_outliers(raw)