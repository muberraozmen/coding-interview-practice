# Sensor Data Normalization
- Language: Python 3  
- Level: Easy
- Goal: Fix the `SensorProcessor` class so that it correctly normalizes signal data.

## Problem Description
You are maintaining a legacy data processing pipeline for IoT sensors. The data comes in
as a nested structure of `SensorReading` objects.

Your task is to implement the `process_signals` method, which must:

1. Flatten the nested data structure into a list of values using recursion
   (already implemented).
2. Reshape the data into a 2D NumPy array (`Signals × TimeSteps`).
3. Normalize each signal by subtracting its average value from every time step in
   that signal (centering the data).
4. Filter out any signals where the maximum value is below a certain threshold
   (noise filtering).

## Known Issue
There is a bug in the normalization logic that causes the tests to fail with a
shape mismatch or incorrect calculation.