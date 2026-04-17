import random
from collections import deque
import matplotlib.pyplot as plt

# -------------------------------
# 🔹 Workload generator
# -------------------------------
def generate_workload(n_pages=50, n_accesses=200):
    """Simulates mixed sequential and random accesses"""
    pages = []
    for i in range(n_accesses):
        if random.random() < 0.6:
            pages.append((i % n_pages) + 1)  # sequential
        else:
            pages.append(random.randint(1, n_pages))  # random
    return pages

# -------------------------------
# 🔹 FIFO Page Replacement
# -------------------------------
def fifo(pages, capacity, prefetch=0, lazy=False):
    q = deque()
    faults = 0
    for i, p in enumerate(pages):
        # Lazy loading: only access page on demand
        if lazy and i < len(pages):
            current_pages = [p]
        else:
            current_pages = [p]

        # Prefetching: add next N pages
        if prefetch > 0:
            current_pages.extend(pages[i+1:i+1+prefetch])

        for cp in current_pages:
            if cp not in q:
                faults += 1
                if len(q) == capacity:
                    q.popleft()
                q.append(cp)
    return faults

# -------------------------------
# 🔹 LRU Page Replacement
# -------------------------------
def lru(pages, capacity, prefetch=0, lazy=False):
    frame = []
    faults = 0
    for i, p in enumerate(pages):
        current_pages = [p] if not lazy else [p]
        if prefetch > 0:
            current_pages.extend(pages[i+1:i+1+prefetch])

        for cp in current_pages:
            if cp in frame:
                frame.remove(cp)
            else:
                faults += 1
                if len(frame) == capacity:
                    frame.pop(0)
            frame.append(cp)
    return faults

# -------------------------------
# 🔹 Simulation Scenarios
# -------------------------------
def simulate_scenarios(pages, capacity):
    scenarios = {
        "Lazy Only": {"lazy": True, "prefetch": 0},
        "Prefetch 2": {"lazy": False, "prefetch": 2},
        "Prefetch 5": {"lazy": False, "prefetch": 5},
        "Memory-mapped": {"lazy": False, "prefetch": 1}  # small prefetch for mmap
    }
    results = {"FIFO": {}, "LRU": {}}
    for algo in results.keys():
        for name, params in scenarios.items():
            if algo == "FIFO":
                results[algo][name] = fifo(pages, capacity, **params)
            else:
                results[algo][name] = lru(pages, capacity, **params)
    return results

# -------------------------------
# 🔹 Main Simulation
# -------------------------------
if __name__ == "__main__":
    memory_capacity = 10
    pages = generate_workload(n_pages=20, n_accesses=100)

    results = simulate_scenarios(pages, memory_capacity)

    print("--- Page Faults for Different Strategies ---")
    for algo, data in results.items():
        print(f"\nAlgorithm: {algo}")
        for scenario, faults in data.items():
            print(f"{scenario}: {faults} page faults")

    # -------------------------------
    # Plot results
    # -------------------------------
    labels = list(results["FIFO"].keys())
    x = range(len(labels))
    width = 0.35

    fifo_vals = list(results["FIFO"].values())
    lru_vals = list(results["LRU"].values())

    plt.figure(figsize=(10,6))
    plt.bar([i - width/2 for i in x], fifo_vals, width=width, label="FIFO")
    plt.bar([i + width/2 for i in x], lru_vals, width=width, label="LRU")
    plt.xticks(x, labels)
    plt.ylabel("Page Faults")
    plt.title("Impact of Prefetching, Lazy Loading, Memory-mapped Files on Page Replacement")
    plt.legend()
    plt.grid(axis='y')
    plt.show()