# Mock Assessment 2: The "Boolean Logic" Trap

## Goal
Fix the `clean_outliers` function.

## Problem
You need to filter data based on multiple conditions:

- Keep values that are not NaN.
- Keep values that are within 2 standard deviations of the mean.

## Bugs
- Python vs NumPy logic. Using `and` / `or` instead of bitwise `&` / `|`.
- NaN comparisons. NaN breaks standard comparisons (e.g., `x > limit` is
  False for NaN, but sometimes logic flips).