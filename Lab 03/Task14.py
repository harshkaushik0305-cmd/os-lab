import random
from collections import deque, defaultdict
import matplotlib.pyplot as plt

# -------------------------------
# 🔹 Workload generator
# -------------------------------
def generate_workload(n_pages=1000, hot_pages=50, cold_pages=950):
    pages = []
    for _ in range(n_pages):
        if random.random() < 0.7:
            pages.append(random.randint(1, hot_pages))
        else:
            pages.append(random.randint(hot_pages + 1, hot_pages + cold_pages))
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
# 🔹 Thrashing Simulation
# -------------------------------
def simulate_thrashing(pages, algorithm, min_frames=5, max_frames=50):
    results = []
    for capacity in range(min_frames, max_frames + 1):
        if algorithm == "FIFO":
            faults = fifo(pages, capacity)
        elif algorithm == "LRU":
            faults = lru(pages, capacity)
        elif algorithm == "LFU":
            faults = lfu(pages, capacity)
        results.append((capacity, faults))
    return results

# -------------------------------
# 🔹 Main simulation
# -------------------------------
if __name__ == "__main__":
    pages = generate_workload(n_pages=1000, hot_pages=50, cold_pages=950)
    algorithms = ["FIFO", "LRU", "LFU"]
    all_results = {}

    for alg in algorithms:
        all_results[alg] = simulate_thrashing(pages, alg, min_frames=5, max_frames=50)

    # -------------------------------
    # Plot page faults vs memory size
    # -------------------------------
    plt.figure(figsize=(10,6))
    for alg in algorithms:
        capacities, faults = zip(*all_results[alg])
        plt.plot(capacities, faults, label=alg)
    plt.xlabel("Number of Frames (Memory Size)")
    plt.ylabel("Page Faults")
    plt.title("Thrashing Analysis under Varying Memory Pressure")
    plt.legend()
    plt.grid(True)
    plt.show()

    # -------------------------------
    # Identify collapse thresholds (where page faults > 80% of pages)
    # -------------------------------
    threshold = {}
    for alg in algorithms:
        capacities, faults = zip(*all_results[alg])
        for cap, f in zip(capacities, faults):
            if f > 0.8 * len(pages):  # threshold for thrashing
                threshold[alg] = cap
                break
    print("\n--- Memory Thresholds for Thrashing ---")
    for alg, cap in threshold.items():
        print(f"{alg}: Thrashing occurs below {cap} frames")