import random
import numpy as np
from collections import defaultdict, deque

# -------------------------------
# 🔹 Workload generator
# -------------------------------
def generate_large_workload(n_pages=1000, hot_pages=50, cold_pages=950):
    pages = []
    for _ in range(n_pages):
        if random.random() < 0.7:
            pages.append(random.randint(1, hot_pages))  # hot pages
        else:
            pages.append(random.randint(hot_pages + 1, hot_pages + cold_pages))  # cold pages
    return pages

# -------------------------------
# 🔹 Page replacement algorithms
# -------------------------------
def fifo(pages, capacity):
    q = deque()
    faults = 0
    for p in pages:
        if p not in q:
            faults += 1
            if len(q) == capacity:
                q.popleft()
            q.append(p)
    return faults

def lru(pages, capacity):
    frame = []
    faults = 0
    for p in pages:
        if p in frame:
            frame.remove(p)
        else:
            faults += 1
            if len(frame) == capacity:
                frame.pop(0)
        frame.append(p)
    return faults

def lfu(pages, capacity):
    frame = []
    freq = defaultdict(int)
    faults = 0
    for p in pages:
        freq[p] += 1
        if p not in frame:
            faults += 1
            if len(frame) == capacity:
                victim = min(frame, key=lambda x: freq[x])
                frame.remove(victim)
            frame.append(p)
    return faults

# -------------------------------
# 🔹 Statistical simulation
# -------------------------------
def simulate_statistical(algorithms, num_runs=50, pages_per_run=1000, capacity=10):
    results = {alg: [] for alg in algorithms}

    for _ in range(num_runs):
        pages = generate_large_workload(n_pages=pages_per_run)
        for alg_name, alg_func in algorithms.items():
            faults = alg_func(pages, capacity)
            results[alg_name].append(faults)

    return results

# -------------------------------
# 🔹 Compute statistics
# -------------------------------
def analyze_results(results):
    stats = {}
    for alg, data in results.items():
        mean = np.mean(data)
        var = np.var(data)
        std = np.std(data)
        ci_low = mean - 1.96 * (std / np.sqrt(len(data)))  # 95% confidence interval
        ci_high = mean + 1.96 * (std / np.sqrt(len(data)))
        # Identify outliers using 1.5*IQR method
        Q1 = np.percentile(data, 25)
        Q3 = np.percentile(data, 75)
        IQR = Q3 - Q1
        outliers = [x for x in data if x < Q1 - 1.5*IQR or x > Q3 + 1.5*IQR]

        stats[alg] = {
            "mean": mean,
            "variance": var,
            "95%_CI": (ci_low, ci_high),
            "outliers": outliers
        }
    return stats

# -------------------------------
# 🔹 Main simulation
# -------------------------------
if __name__ == "__main__":
    algorithms = {"FIFO": fifo, "LRU": lru, "LFU": lfu}
    results = simulate_statistical(algorithms, num_runs=50, pages_per_run=1000, capacity=10)
    stats = analyze_results(results)

    print("\n--- Page Fault Statistics ---")
    for alg, s in stats.items():
        print(f"\nAlgorithm: {alg}")
        print(f"Mean Page Faults      : {s['mean']:.2f}")
        print(f"Variance              : {s['variance']:.2f}")
        print(f"95% Confidence Interval: ({s['95%_CI'][0]:.2f}, {s['95%_CI'][1]:.2f})")
        print(f"Number of Outliers    : {len(s['outliers'])}")