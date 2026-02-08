# "QuantStream" Real-Time Data Pipeline
- Language: Python 3  
- Level: Medium

## Problem Description
You are maintaining a high-frequency trading data processor. The system
receives a stream of "Tick" data (Symbol, Price, Volume). The pipeline has
four critical stages:

1. Ingestion and parsing: Convert raw string data (e.g., "AAPL,150.5,100")
   into structured data.
2. Moving average calculation: Maintain a rolling window of prices to
   calculate a Simple Moving Average (SMA).
3. Signal generation: Generate "BUY" or "SELL" signals based on price
   crossovers (Price > SMA = Buy).
4. Reporting: Return a summary of current positions.

## Notes
The codebase is riddled with errors. There are logic bugs, type errors, memory
leaks, and return type mismatches.