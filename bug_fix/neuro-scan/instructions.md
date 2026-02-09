# NeuroScan Neural Activity Monitor

- **Language:** Python 3 (NumPy)
- **Level:** Easy
- **Goal:** Fix a buggy `NeuralAnalyzer` class that processes simulated neuron firing data. The code crashes, produces wrong shapes, or calculates incorrect statistics due to misunderstanding NumPy broadcasting and types.

## Problem Description
You are processing data from a simulated neural network layer. The system tracks:

- **Neuron IDs:** Integers representing which neuron fired.
- **Activation Strengths:** Floats representing the signal intensity.
- **Layer Weights:** A matrix of weights for downstream processing.

## Pipeline Requirements
- **Initialize:** Create random weight matrices reproducibly.
- **Normalize:** Scale activation data to the `[0, 1]` range per sample.
- **Histogram:** Count how many times each neuron fired.
- **Filter:** Identify "dead" neurons (never fired) and "hyperactive" neurons.