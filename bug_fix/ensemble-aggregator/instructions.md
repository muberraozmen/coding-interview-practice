# Mock Assessment: Weighted Ensemble Classifier
- Language: Python 3  
- Level: Easy
- Goal: Debug the `EnsembleAggregator` class

## Problem Description
You are working on a machine learning pipeline that aggregates predictions from multiple weak classifiers. The system receives an array of integer predictions (class IDs) and an array of confidence weights.

## Task
Fix the `aggregate_predictions` method. It must:

1. Count the total weighted votes for each class ID using `np.bincount`.
2. Handle missing classes. If the input only contains class 0 and 2, but the system supports 5 classes, the output array must still have length 5.
3. Identify active classes. Find which classes received at least one vote using `np.nonzero`.
4. Add noise. Break ties by adding small random jitter using `np.random.RandomState`.
5. Normalize. Convert the weighted scores into probabilities (0.0 to 1.0).

## Known Issues
- Tests fail with `IndexError` regarding array shapes.
- Probability normalization seems slightly off or causes broadcasting errors.
- Active class detection behaves inconsistently.