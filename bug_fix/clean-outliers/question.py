import numpy as np

def clean_outliers(data):
    """
    data: 1D numpy array of floats, potentially containing NaNs.
    """
    mean = np.nanmean(data)
    std = np.nanstd(data)
    
    limit_low = mean - 2 * std
    limit_high = mean + 2 * std

    is_valid_low = data >= limit_low
    is_valid_high = data <= limit_high
    is_not_nan = ~np.isnan(data)

    mask = is_valid_low and is_valid_high and is_not_nan
    
    return data[mask]