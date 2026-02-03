# Metrics Database

Language: Python 3  
Level: Easy
Goal: Implement a class `MetricsDatabase` that stores high-frequency metric data and performs efficient range queries and aggregations.

---

## Level 1: Ingestion & Storage

**Requirement:** Implement `add_metric` and `get_latest`.

* **`add_metric(name: str, timestamp: int, value: float)`**
    * Stores a data point for the given metric.
    * **Crucial Constraint:** Timestamps are **NOT** guaranteed to arrive in order. You might receive `t=100` after `t=105`. However, internal storage and queries must rely on data being sorted by time.

* **`get_latest(name: str) -> float | None`**
    * Returns the value of the metric with the **highest timestamp** added so far for that name.
    * Returns `None` if no data exists for that name.

---

## Level 2: Range Queries (The Bisect Challenge)

**Requirement:** Implement `get_average` using efficient search.

* **`get_average(name: str, start_time: int, end_time: int) -> float | None`**
    * Calculates the average value of the metric `name` for all data points where `start_time <= timestamp <= end_time`.
    * Returns `None` if no data points exist in that range.
    * **Constraint:** You cannot iterate through the entire history of the metric to find the range. You must find the relevant time slice efficiently (using Binary Search logic).

---

## Level 3: Nearest Neighbor (Gap Filling)

**Requirement:** Implement `get_value_at` to handle missing timestamps.

* **`get_value_at(name: str, timestamp: int) -> float | None`**
    * Returns the value at the exact `timestamp`.
    * If there is no data point at that exact time, return the value of the **closest previous** data point (floor).
    * If the query is strictly before the first recorded timestamp, return `None`.
    * **Example:**
        * Recorded Data: `(t=100, v=10)`, `(t=200, v=20)`
        * Query `t=150` -> Returns `10` (from `t=100`)
        * Query `t=90` -> Returns `None`

---

## Level 4: High-Volume Optimization (Pruning)

**Requirement:** Implement `prune_old_data` for memory management.

* **`prune_old_data(retention_time: int)`**
    * Removes **ALL** data points across **ALL** metrics that are older than `max_timestamp_in_system - retention_time`.
    * **Constraint:** This operation must be efficient. If the system contains 1 million data points, iterating through them one by one to delete them will result in a Time Limit Exceeded failure. You must optimize the deletion process (e.g., bulk slicing).

---

# Skeleton

```python
class MetricsDatabase:
    def __init__(self):
        pass

    def add_metric(self, name, timestamp, value):
        pass

    def get_latest(self, name):
        pass

    def get_average(self, name, start_time, end_time):
        pass

    def get_value_at(self, name, timestamp):
        pass

    def prune_old_data(self, retention_time):
        pass
```