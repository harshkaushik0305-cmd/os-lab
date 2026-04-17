import random
from collections import deque

# -------------------------------
# 🔹 Generate Mixed Workload
# -------------------------------
def mixed_workload(n=2000, hot_size=5, cold_size=50):
    hot_pages = [i for i in range(hot_size)]
    cold_pages = [i+100 for i in range(cold_size)]

    pages = []
    for _ in range(n):
        if random.random() < 0.8:  # 80% hot
            pages.append(random.choice(hot_pages))
        else:
            pages.append(random.choice(cold_pages))
    return pages


# -------------------------------
# 🔹 Algorithms
# -------------------------------

def fifo(pages, capacity):
    frame = deque()
    faults = 0
    hits = 0

    for p in pages:
        if p in frame:
            hits += 1
        else:
            faults += 1
            if len(frame) == capacity:
                frame.popleft()
            frame.append(p)
    return faults, hits


def lru(pages, capacity):
    frame = []
    faults = 0
    hits = 0

    for p in pages:
        if p in frame:
            hits += 1
            frame.remove(p)
        else:
            faults += 1
            if len(frame) == capacity:
                frame.pop(0)
        frame.append(p)
    return faults, hits


def clock(pages, capacity):
    frame = [None]*capacity
    ref = [0]*capacity
    pointer = 0
    faults = 0
    hits = 0

    for p in pages:
        if p in frame:
            hits += 1
            ref[frame.index(p)] = 1
            continue

        faults += 1
        while True:
            if ref[pointer] == 0:
                frame[pointer] = p
                ref[pointer] = 1
                pointer = (pointer + 1) % capacity
                break
            else:
                ref[pointer] = 0
                pointer = (pointer + 1) % capacity

    return faults, hits


# -------------------------------
# 🔹 Metrics
# -------------------------------

def metrics(faults, hits, capacity):
    total = faults + hits
    hit_ratio = hits / total
    fault_ratio = faults / total
    utilization = min(1.0, (hits / capacity))  # rough estimate

    return hit_ratio, fault_ratio, utilization


# -------------------------------
# 🔹 Simulation
# -------------------------------

pages = mixed_workload()
capacity = 10

results = {}

for name, algo in [("FIFO", fifo), ("LRU", lru), ("Clock", clock)]:
    faults, hits = algo(pages, capacity)
    hit_ratio, fault_ratio, util = metrics(faults, hits, capacity)

    results[name] = {
        "faults": faults,
        "hits": hits,
        "hit_ratio": hit_ratio,
        "utilization": util
    }

# Print results
for k, v in results.items():
    print(f"\n{k}:")
    for key, val in v.items():
        print(f"{key}: {val:.3f}" if isinstance(val, float) else f"{key}: {val}")