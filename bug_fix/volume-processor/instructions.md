# MediVol 4D Tumor Tracker

- **Language:** Python 3 (NumPy)
- **Level:** Medium
- **Goal:** Fix a `VolumeProcessor` class that analyzes 4D medical scans. The code fails due to shape mismatches in high-dimensional broadcasting, incorrect axis reduction, and memory-inefficient operations.

## Problem Description
You receive a batch of 4D fMRI scans.

- **Input Shape:** `(Batch, Time, Depth, Height, Width)` -> `(B, T, D, H, W)`

## Tasks
- **Temporal Smoothing:** Average the signal over a sliding time window.
- **Background Removal:** Subtract the mean intensity per voxel across the batch.
- **Hotspot Detection:** Find coordinates `(b, t, d, h, w)` where intensity > threshold.
- **ROI Extraction:** Extract a small 3D cube around the most intense point.