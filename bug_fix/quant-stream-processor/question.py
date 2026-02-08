import numpy as np
from collections import deque, defaultdict

# --- HELPER FUNCTIONS ---

def parse_tick_data(raw_string):
    """
    Parses 'SYMBOL,PRICE,VOLUME' string.
    Expected: "AAPL,150.25,100" -> ("AAPL", 150.25, 100)
    """
    try:
        parts = raw_string.split(",")
        # BUG 1: Potential IndexError if string is empty or malformed (e.g. "AAPL,100")
        symbol = parts[0]
        
        # BUG 2: Type Error. Price is stored as a string, but math operations need float.
        price = parts[1] 
        
        volume = int(parts[2])
        return symbol, price, volume
    except (ValueError, IndexError):
        return None

def calculate_sma(prices, window_size):
    """
    Calculates Simple Moving Average of a list of prices.
    """
    if not prices:
        return 0.0
    
    # BUG 3: Logic Error. SMA should be calculated on the LAST 'window_size' elements.
    # This currently slices from the BEGINNING [0 : window_size].
    relevant_prices = prices[:window_size] 
    
    # BUG 4: Potential Division by Zero check missing if relevant_prices ends up empty? 
    # (Though 'if not prices' catches the main case).
    return sum(relevant_prices) / len(relevant_prices)

# --- MAIN CLASS ---

class QuantStreamProcessor:
    def __init__(self, window_size=5):
        self.window_size = window_size
        
        # storage for price history per symbol
        self.price_history = defaultdict(deque) 
        
        self.positions = {} # Tracks current "BUY" or "SELL" state
        self.trade_log = []

    def ingest_stream(self, data_stream):
        """
        Process a list of raw data strings.
        """
        for data_point in data_stream:
            parsed = parse_tick_data(data_point)
            
            # BUG 5: None Check Failure
            # If parse_tick_data returns None (for bad data), this unpacking will crash.
            symbol, price, volume = parsed 
            
            self._process_tick(symbol, price)

    def _process_tick(self, symbol, price):
        # Update History
        history = self.price_history[symbol]
        history.append(price)
        
        # BUG 6: Memory Leak / Unbounded Growth
        # The deque grows forever. We only need the last 'window_size' items.
        # Missing logic to popleft() if len > window_size.
        
        # Calculate SMA
        # Note: history is a deque, calculate_sma expects a list (or sliceable)
        sma = calculate_sma(list(history), self.window_size)
        
        # Generate Signal
        self._generate_signal(symbol, price, sma)

    def _generate_signal(self, symbol, current_price, sma):
        current_pos = self.positions.get(symbol, "NEUTRAL")
        
        # BUG 7: Comparison Error (Type Mismatch)
        # If 'current_price' is still a String (from Bug 2), this > comparison crashes.
        if current_price > sma and current_pos != "BUY":
            self.positions[symbol] = "BUY"
            self.trade_log.append(f"BUY {symbol} @ {current_price}")
            
        elif current_price < sma and current_pos != "SELL":
            self.positions[symbol] = "SELL"
            self.trade_log.append(f"SELL {symbol} @ {current_price}")

    def get_portfolio_summary(self):
        """
        Returns a summary of current positions as a DICTIONARY.
        Expected: {"AAPL": "BUY", "GOOG": "SELL"}
        """
        summary = []
        for sym, pos in self.positions.items():
            summary.append((sym, pos))
            
        # BUG 8: Wrong Return Type
        # The docstring and tests expect a Dictionary, but we are returning a List of tuples.
        return summary