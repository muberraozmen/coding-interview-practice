import numpy as np
from collections import deque, defaultdict
import pdb

# --- HELPER FUNCTIONS ---

def parse_tick_data(raw_string):
    """
    Parses 'SYMBOL,PRICE,VOLUME' string.
    Expected: "AAPL,150.25,100" -> ("AAPL", 150.25, 100)
    """
    try:
        parts = raw_string.split(",")
        symbol = str(parts[0])
        
        price = float(parts[1])
        
        volume = int(parts[2])

        return symbol, price, volume
    
    except (ValueError, IndexError):
        return None

def calculate_sma(prices, window_size):
    """
    Calculates Simple Moving Average of a list of prices.
    """
    if not prices:
        return None

    if len(prices) <= window_size:
        return sum(prices)/len(prices)
    
    relevant_prices = prices[-window_size:] 
    return sum(relevant_prices) / len(relevant_prices)

# --- MAIN CLASS ---

class QuantStreamProcessor:
    def __init__(self, window_size=5):
        self.window_size = window_size
        
        self.price_history = defaultdict(deque) 
        
        self.positions = {} 

        self.trade_log = []

    def ingest_stream(self, data_stream):
        """
        Process a list of raw data strings.
        """
        for data_point in data_stream:
            parsed = parse_tick_data(data_point)
            if parsed:
                symbol, price, volume = parsed 
                self._process_tick(symbol, price)

    def _process_tick(self, symbol, price):
        history = self.price_history[symbol]
        history.append(price)

        while len(history) > self.window_size:
            history.popleft()

        sma = calculate_sma(list(history), self.window_size)
        
        self._generate_signal(symbol, price, sma)

    def _generate_signal(self, symbol, current_price, sma):
        current_pos = self.positions.get(symbol, "NEUTRAL")
        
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
        summary = {}
        for sym, pos in self.positions.items():
            summary[sym] = pos
            
        return summary
