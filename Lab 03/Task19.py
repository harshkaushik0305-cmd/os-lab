import random
from collections import defaultdict, deque
import matplotlib.pyplot as plt

# -------------------------------
# 🔹 Workload Generators
# -------------------------------
def sequential_access(n_pages=100, n_accesses=500):
    pages = []
    for _ in range(n_accesses):
        pages.append((_ % n_pages) + 1)
    return pages

def random_access(n_pages=100, n_accesses=500):
    pages = [random.randint(1, n_pages) for _ in range(n_accesses)]
    return pages

# -------------------------------
# 🔹 Page Replacement Algorithms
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
# 🔹 Simulation
# -------------------------------
def simulate_algorithms(pages, capacity):
    return {
        "FIFO": fifo(pages, capacity),
        "LRU": lru(pages, capacity),
        "LFU": lfu(pages, capacity)
    }

# -------------------------------
# 🔹 Main Simulation
# -------------------------------
if __name__ == "__main__":
    memory_capacity = 20
    n_pages = 50
    n_accesses = 500

    workloads = {
        "Sequential": sequential_access(n_pages, n_accesses),
        "Random": random_access(n_pages, n_accesses)
    }

    results = {}
    for pattern, pages in workloads.items():
        results[pattern] = simulate_algorithms(pages, memory_capacity)

    # -------------------------------
    # Display results
    # -------------------------------
    print("--- Page Faults Comparison ---")
    for pattern, data in results.items():
        print(f"\n{pattern} Access Pattern:")
        for alg, faults in data.items():
            print(f"{alg}: {faults} page faults")

    # -------------------------------
    # Plot comparison
    # -------------------------------
    plt.figure(figsize=(8,5))
    for pattern, data in results.items():
        algs = list(data.keys())
        faults = list(data.values())
        plt.bar([f"{a}\n{pattern}" for a in algs], faults, alpha=0.7)
    plt.ylabel("Page Faults")
    plt.title("Page Replacement Algorithms: Sequential vs Random Access")
    plt.grid(axis='y')
    plt.show()