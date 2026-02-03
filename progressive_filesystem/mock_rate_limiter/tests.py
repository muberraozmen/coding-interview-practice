import unittest
from solution import *


class TestRateLimiter(unittest.TestCase):
    def setUp(self):
        """Runs before every test method."""
        self.limiter = RateLimiter(max_requests=2, window_size_ms=1000)

    def test_level_1_basic_counting(self):
        """Basic per-user limit check."""
        self.assertTrue(self.limiter.allow_request("user_1", 100))
        self.assertTrue(self.limiter.allow_request("user_1", 200))
        self.assertFalse(self.limiter.allow_request("user_1", 300))
        self.assertTrue(self.limiter.allow_request("user_2", 400))

    def test_level_2_sliding_window(self):
        """Requests expire outside the window."""
        limiter = RateLimiter(max_requests=2, window_size_ms=100)
        self.assertTrue(limiter.allow_request("user_1", 10))
        self.assertTrue(limiter.allow_request("user_1", 20))
        self.assertFalse(limiter.allow_request("user_1", 30))
        self.assertTrue(limiter.allow_request("user_1", 120))

    def test_level_3_system_limit(self):
        """Global system limit blocks across users."""
        limiter = RateLimiter(max_requests=5, window_size_ms=1000, system_limit=2)
        self.assertTrue(limiter.allow_request("alice", 100))
        self.assertTrue(limiter.allow_request("bob", 100))
        self.assertFalse(limiter.allow_request("alice", 101))

    def test_system_limit_does_not_consume_on_reject(self):
        """Rejected requests should not consume system capacity."""
        limiter = RateLimiter(max_requests=5, window_size_ms=100, system_limit=1)
        self.assertTrue(limiter.allow_request("alice", 0))
        self.assertFalse(limiter.allow_request("bob", 1))
        self.assertTrue(limiter.allow_request("bob", 150))

    def test_level_4_system_load(self):
        """System load reports active requests in window."""
        limiter = RateLimiter(max_requests=5, window_size_ms=100, system_limit=4)
        limiter.allow_request("u1", 0)
        limiter.allow_request("u2", 10)
        limiter.allow_request("u3", 20)
        self.assertEqual(limiter.get_system_load(20), 0.75)
        self.assertEqual(limiter.get_system_load(150), 0.0)


if __name__ == '__main__':
    unittest.main()
