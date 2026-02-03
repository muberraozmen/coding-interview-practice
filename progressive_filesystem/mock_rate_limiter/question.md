# Rate Limiter
Language: Python 3 
Level: Easy 
Goal: Implement a class `RateLimiter` that enforces limits on user requests.

## Level 1: Basic Token Bucket
Requirement: Implement a `RateLimiter` class.

The constructor takes `max_requests` (int) and `window_size_ms` (int).

Implement a method `allow_request(user_id: str, timestamp: int) -> bool`.

For Level 1, ignore `window_size_ms`. Just ensure a user has not made more than `max_requests` total in the entire history.

Return `True` if the request is allowed, `False` otherwise.

**Example:**

```python
limiter = RateLimiter(max_requests=2, window_size_ms=1000)
print(limiter.allow_request("user_1", 100)) # True (1st req)
print(limiter.allow_request("user_1", 200)) # True (2nd req)
print(limiter.allow_request("user_1", 300)) # False (Limit reached)
print(limiter.allow_request("user_2", 400)) # True (user_2 is new)
```

## Level 2: The Sliding Window
Requirement: Update `allow_request` to respect the `window_size_ms`.

A user is allowed a request if they have made fewer than `max_requests` in the last `window_size_ms` milliseconds (inclusive).

Requests older than `current_timestamp` - `window_size_ms` should be ignored.

**Example:**

```python
limiter = RateLimiter(max_requests=2, window_size_ms=100) # 100ms window
print(limiter.allow_request("user_1", 10))  # True
print(limiter.allow_request("user_1", 20))  # True
print(limiter.allow_request("user_1", 30))  # False (2 requests in [0, 30])
# ... Time passes ...
print(limiter.allow_request("user_1", 120)) # True (Request at 10 expired)
```

## Level 3: Global Limits & System Ban
Requirement: Add a new rule: Global System Limit.

The constructor now takes an optional `system_limit` (int).

If the total requests across ALL users in the current window exceeds `system_limit`, reject the request (return `False`), even if that specific user has tokens left.

**Example:**

```python
# User limit: 5, System limit: 2
limiter = RateLimiter(max_requests=5, window_size_ms=1000, system_limit=2)
print(limiter.allow_request("alice", 100)) # True
print(limiter.allow_request("bob", 100))   # True
print(limiter.allow_request("alice", 101)) # False (System limit of 2 reached)
```

## Level 4: High-Scale Optimization (The Filter)
Requirement: The system is now processing millions of requests.

You implement a new method: `get_system_load(timestamp: int) -> float`.

Return the ratio of `(Total Requests in Window) / system_limit`.

Constraint: This function will be called very frequently. If you iterate through a list of millions of timestamps to calculate the count, you will fail the performance tests (Time Limit Exceeded).

Hint: You need to optimize how you store and retrieve the count of active requests.


# Skeleton

```python
class RateLimiter:
    def __init__(self, max_requests, window_size_ms, system_limit=float('inf')):
        pass

    def allow_request(self, user_id, timestamp):
        pass

    def get_system_load(self, timestamp):
        pass
```