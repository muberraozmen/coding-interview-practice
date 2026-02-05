# Similarity Engine
- Language: Python 3  
- Level: Easy

## Goal
Fix the `calculate_similarity` function.

## Problem
You are building a search engine. You have a matrix of document vectors
(`doc_matrix`) and a query vector (`query_vec`). You need to calculate the
cosine similarity between the query and every document.

## Formula
`CosSim(A, B) = (A · B) / (||A|| * ||B||)`

## Bugs
- Broadcasting error. The normalization division fails or broadcasts
  incorrectly.
- Floating point crash. The code sometimes produces NaN or crashes due to
  negative numbers inside a square root (caused by floating point rounding
  errors like `1.0 - 1.000000000001`).