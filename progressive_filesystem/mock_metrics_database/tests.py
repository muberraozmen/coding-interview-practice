import unittest
from solution import *


class TestMetricsDatabase(unittest.TestCase):
    def setUp(self):
        """Runs before every test method."""
        self.db = MetricsDatabase()

    def test_level_1_latest_out_of_order(self):
        """Latest is based on max timestamp, not insertion order."""
        self.db.add_metric("cpu", 200, 0.4)
        self.db.add_metric("cpu", 100, 0.1)
        self.assertEqual(self.db.get_latest("cpu"), 0.4)
        self.assertIsNone(self.db.get_latest("mem"))

    def test_level_2_range_average(self):
        """Average uses only points within inclusive range."""
        self.db.add_metric("latency", 10, 10.0)
        self.db.add_metric("latency", 20, 30.0)
        self.db.add_metric("latency", 30, 50.0)
        self.assertEqual(self.db.get_average("latency", 10, 20), 20.0)
        self.assertIsNone(self.db.get_average("latency", 40, 50))

    def test_level_3_get_value_at_floor(self):
        """Exact match or closest previous value."""
        self.db.add_metric("qps", 100, 1.0)
        self.db.add_metric("qps", 200, 2.0)
        self.assertEqual(self.db.get_value_at("qps", 200), 2.0)
        self.assertEqual(self.db.get_value_at("qps", 150), 1.0)
        self.assertIsNone(self.db.get_value_at("qps", 50))

    def test_level_4_prune_old_data(self):
        """Pruning removes old data efficiently."""
        self.db.add_metric("cpu", 100, 0.1)
        self.db.add_metric("cpu", 200, 0.2)
        self.db.add_metric("mem", 150, 0.3)
        self.db.add_metric("mem", 250, 0.4)

        # max_timestamp is 250, retention 100 keeps >= 150
        self.db.prune_old_data(100)

        self.assertEqual(self.db.get_value_at("cpu", 200), 0.2)
        self.assertIsNone(self.db.get_value_at("cpu", 100))
        self.assertEqual(self.db.get_latest("mem"), 0.4)


if __name__ == '__main__':
    unittest.main()
