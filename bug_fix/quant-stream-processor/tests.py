import unittest
from collections import deque

from solution import QuantStreamProcessor, parse_tick_data, calculate_sma

class TestQuantStream(unittest.TestCase):
    
    def setUp(self):
        self.processor = QuantStreamProcessor(window_size=3)

    # --- TEST HELPER FUNCTIONS ---
    
    def test_parsing_valid(self):
        # Checks Bug 1 (Split safety) & Bug 2 (Type Casting)
        res = parse_tick_data("GOOG,100.0,50")
        self.assertEqual(res, ("GOOG", 100.0, 50))
        self.assertIsInstance(res[1], float, "Price must be a float")

    def test_parsing_invalid(self):
        # Checks Bug 1 & 5 safety
        res = parse_tick_data("BAD_DATA_NO_COMMA")
        self.assertIsNone(res, "Should return None for bad data")

    def test_sma_logic(self):
        # Checks Bug 3 (Slicing logic)
        prices = [10.0, 20.0, 30.0, 40.0, 50.0]
        # Window size 3. Should average last 3: [30, 40, 50] -> 40.0
        # Buggy code currently averages first 3: [10, 20, 30] -> 20.0
        sma = calculate_sma(prices, 3)
        self.assertEqual(sma, 40.0, "SMA should be calculated on the LATEST prices (end of list)")

    # --- TEST MAIN FLOW ---

    def test_ingest_crash_handling(self):
        # Checks Bug 5 (Unpacking None)
        bad_stream = ["AAPL,150,10", "GARBAGE_DATA", "MSFT,200,10"]
        try:
            self.processor.ingest_stream(bad_stream)
        except TypeError:
            self.fail("Crash handling None return from parser (did not skip bad data)")

    def test_type_comparison_crash(self):
        # Checks Bug 7 (String vs Float comparison)
        # This will crash if Price wasn't cast to float in parser
        stream = ["AAPL,100,10", "AAPL,101,10", "AAPL,102,10"]
        try:
            self.processor.ingest_stream(stream)
        except TypeError as e:
            self.fail(f"Comparison Crash (Str > Float?): {e}")

    def test_memory_window(self):
        # Checks Bug 6 (Deque unbounded growth)
        # We ingest 100 items. Window size is 3. 
        # The stored history should NOT contain 100 items.
        stream = [f"A,{i},1" for i in range(100)]
        self.processor.ingest_stream(stream)
        
        stored_history = self.processor.price_history["A"]
        self.assertLessEqual(len(stored_history), 3, "History should not exceed window size (Memory Leak)")

    def test_signal_generation(self):
        # Checks general logic (dependent on fixing previous bugs)
        # t1: 100. SMA=[100]. 
        # t2: 110. SMA=[100, 110] -> 105. Price(110) > SMA(105) -> BUY
        # t3: 90.  SMA=[100, 110, 90] -> 100. Price(90) < SMA(100) -> SELL
        
        stream = ["TSLA,100,1", "TSLA,110,1", "TSLA,90,1"]
        self.processor.ingest_stream(stream)
        
        log = self.processor.trade_log
        self.assertTrue(any("BUY TSLA" in s for s in log), "Should have a BUY signal")
        self.assertTrue(any("SELL TSLA" in s for s in log), "Should have a SELL signal")

    def test_return_type(self):
        # Checks Bug 8 (Wrong Return Type)
        self.processor.positions = {"AAPL": "BUY"}
        summary = self.processor.get_portfolio_summary()
        self.assertIsInstance(summary, dict, "Summary should be a dictionary")

if __name__ == '__main__':
    unittest.main()