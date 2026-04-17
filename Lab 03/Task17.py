import random
from collections import defaultdict, deque
import threading

# -------------------------------
# 🔹 Synthetic multi-threaded workload
# -------------------------------
def generate_thread_workload(thread_id, n_pages=200, hot_pages=20, cold_pages=80):
    pages = []
    for _ in range(n_pages):
        if random.random() < 0.7:
            pages.append(random.randint(1, hot_pages))
        else:
            pages.append(random.randint(hot_pages + 1, hot_pages + cold_pages))
    return pages

# -------------------------------
# 🔹 Aging-bit LRU
# -------------------------------
class AgingLRU:
    def __init__(self, capacity, counter_bits=8):
        self.capacity = capacity
        self.memory = {}
        self.age = {}
        self.counter_max = (1 << counter_bits) - 1

    def access(self, page):
        # Shift all counters
        for p in self.age:
            self.age[p] >>= 1
        # Set MSB for accessed page
        if page in self.memory:
            self.age[page] |= 1 << (self.counter_max.bit_length()-1)
            return False  # hit
        else:
            if len(self.memory) >= self.capacity:
                # Evict page with smallest counter
                victim = min(self.age, key=lambda k: self.age[k])
                del self.memory[victim]
                del self.age[victim]
            self.memory[page] = True
            self.age[page] = 1 << (self.counter_max.bit_length()-1)
            return True  # page fault

# -------------------------------
# 🔹 Hybrid LRU+LFU
# -------------------------------
class HybridLRULFU:
    def __init__(self, capacity):
        self.capacity = capacity
        self.memory = {}
        self.freq = defaultdict(int)
        self.recent = {}

    def access(self, page, step):
        self.freq[page] += 1
        self.recent[page] = step
        if page in self.memory:
            return False
        else:
            if len(self.memory) >= self.capacity:
                # Hybrid: weighted eviction = freq + age
                scores = {p: self.freq[p] + (step - self.recent[p]) for p in self.memory}
                victim = max(scores, key=scores.get)
                del self.memory[victim]
            self.memory[page] = True
            return True

# -------------------------------
# 🔹 Thread simulation
# -------------------------------
def simulate_thread(thread_id, pages, policy, capacity, result_dict):
    faults = 0
    if policy == "AgingLRU":
        mem = AgingLRU(capacity)
        for p in pages:
            if mem.access(p):
                faults += 1
    elif policy == "HybridLRULFU":
        mem = HybridLRULFU(capacity)
        for step, p in enumerate(pages):
            if mem.access(p, step):
                faults += 1
    result_dict[thread_id] = faults

# -------------------------------
# 🔹 Main simulation
# -------------------------------
if __name__ == "__main__":
    n_threads = 5
    capacity = 20
    policies = ["AgingLRU", "HybridLRULFU"]

    # Generate workloads
    workloads = [generate_thread_workload(t) for t in range(n_threads)]

    for policy in policies:
        threads = []
        results = {}
        for t_id in range(n_threads):
            thread = threading.Thread(target=simulate_thread, args=(t_id, workloads[t_id], policy, capacity, results))
            threads.append(thread)
            thread.start()
        for thread in threads:
            thread.join()
        total_faults = sum(results.values())
        print(f"\nPolicy: {policy}")
        print(f"Total Page Faults across {n_threads} threads: {total_faults}")