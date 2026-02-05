# Clean Outliers
- Language: Python 3  
- Level: Easy

## Problem Description
You need to filter data based on multiple conditions:

- Keep values that are not NaN.
- Keep values that are within 2 standard deviations of the mean.

## Bugs
- Python vs NumPy logic. Using `and` / `or` instead of bitwise `&` / `|`.
- NaN comparisons. NaN breaks standard comparisons (e.g., `x > limit` is
  False for NaN, but sometimes logic flips).