import bisect
from collections import defaultdict

class MetricsDatabase:
    def __init__(self):
        # name -> sorted list of (timestamp, value)
        self.metrics = defaultdict(list)
        # Track max timestamp for pruning
        self.max_timestamp = float("-inf")

    def add_metric(self, name, timestamp, value):
        # Step 1: update global max timestamp
        self.max_timestamp = max(self.max_timestamp, timestamp)
        # Step 2: insert into sorted list
        bisect.insort(self.metrics[name], (timestamp, value))

    def get_latest(self, name):
        # Step 1: missing metric -> None
        if name not in self.metrics:
            return None
        # Step 2: last item is max timestamp
        metric = self.metrics.get(name)
        return metric[-1][1]
    
    def get_average(self, name, start_time, end_time):
        # Step 1: missing metric -> None
        if name not in self.metrics:
            return None
        metric = self.metrics.get(name)
        
        # Step 2: find slice bounds with binary search
        start_idx = bisect.bisect_left(metric, (start_time, float('-inf')))
        end_idx = bisect.bisect_right(metric, (end_time, float('inf'))) 
        filtered = metric[start_idx:end_idx]
        if len(filtered) == 0:
            return None

        # Step 3: sum only the sliced range
        sum_metrics = 0
        for (t, m) in filtered:
            sum_metrics += m
            
        # Step 4: return average
        return sum_metrics/len(filtered)

    def get_value_at(self, name, timestamp):
        # Step 1: missing metric -> None
        if name not in self.metrics:
            return None
        metric = self.metrics.get(name)

        # Step 2: rightmost index <= timestamp
        idx = bisect.bisect_right(metric, (timestamp, float('inf')))
        if idx == 0:
            return None
        
        # Step 3: return closest previous value
        return metric[idx-1][1]

    def prune_old_data(self, retention_time):
        # Step 1: no data -> nothing to prune
        if self.max_timestamp == float("-inf"):
            return 
        cutoff = self.max_timestamp - retention_time

        # Step 2: prune each metric with a slice
        for name in list(self.metrics.keys()):
            metric = self.metrics[name]

            idx = bisect.bisect_left(metric, (cutoff, float("-inf")))

            if idx > 0:
                self.metrics[name] = metric[idx:]

            if not self.metrics[name]:
                del self.metrics[name]

        # Step 3: reset max timestamp if empty
        if not self.metrics:
            self.max_timestamp = float("-inf")
