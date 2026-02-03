from collections import deque, defaultdict

class RateLimiter:
    def __init__(self, max_requests, window_size_ms, system_limit=float('inf')):
        self.max_requests = max_requests
        self.window_size_ms = window_size_ms
        self.system_limit = system_limit
        
        # Per-user queues of timestamps
        self.user_requests = defaultdict(deque)
        # Global queue of timestamps
        self.system_requests = deque() 

    def _clean_queue(self, q, current_ts):
        # Step 1: remove timestamps older than window
        while q and current_ts - q[0] >= self.window_size_ms:
            q.popleft()

    def allow_request(self, user_id, timestamp):
        # Step 1: clean global queue
        self._clean_queue(self.system_requests, timestamp)
        
        # Step 2: enforce system limit
        if len(self.system_requests) >= self.system_limit:
            return False

        # Step 3: clean per-user queue
        user_q = self.user_requests[user_id]
        self._clean_queue(user_q, timestamp)

        # Step 4: enforce per-user limit
        if len(user_q) >= self.max_requests:
            return False

        # Step 5: record request only when allowed
        user_q.append(timestamp)
        self.system_requests.append(timestamp)
        return True

    def get_system_load(self, timestamp):
        # Step 1: clean global queue for accurate count
        self._clean_queue(self.system_requests, timestamp)
        
        # Step 2: handle unlimited/disabled limit
        if self.system_limit == float('inf') or self.system_limit == 0:
            return 0.0
            
        # Step 3: return active/limit ratio
        return len(self.system_requests) / self.system_limit