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
# 🔹 Page Replacement Algorithms with CPU cycle estimation
# -------------------------------
def fifo(pages, capacity):
    q = deque()
    faults = 0
    cpu_cycles = 0
    for p in pages:
        cpu_cycles += 1  # check if in memory
        if p not in q:
            faults += 1
            cpu_cycles += 1  # page replacement step
            if len(q) == capacity:
                q.popleft()
            q.append(p)
    return faults, cpu_cycles

def lru(pages, capacity):
    frame = []
    faults = 0
    cpu_cycles = 0
    for p in pages:
        cpu_cycles += 1  # check if in memory
        if p in frame:
            frame.remove(p)
            cpu_cycles += 1  # update position
        else:
            faults += 1
            if len(frame) == capacity:
                frame.pop(0)
                cpu_cycles += 1  # remove LRU
        frame.append(p)
        cpu_cycles += 1  # append new page
    return faults, cpu_cycles

def lfu(pages, capacity):
    frame = []
    freq = defaultdict(int)
    faults = 0
    cpu_cycles = 0
    for p in pages:
        cpu_cycles += 1  # access
        freq[p] += 1
        if p not in frame:
            faults += 1
            if len(frame) == capacity:
                victim = min(frame, key=lambda x: freq[x])
                frame.remove(victim)
                cpu_cycles += 1  # remove LFU
            frame.append(p)
            cpu_cycles += 1  # add new page
    return faults, cpu_cycles

# -------------------------------
# 🔹 Simulation for multiple memory sizes
# -------------------------------
def simulate_cost_benefit(pages, algorithms, memory_sizes):
    results = {alg: [] for alg in algorithms}
    for mem in memory_sizes:
        for alg_name, alg_func in algorithms.items():
            faults, cycles = alg_func(pages, mem)
            results[alg_name].append({
                "memory": mem,
                "faults": faults,
                "cpu_cycles": cycles,
                "cost_benefit": faults / (mem + cycles * 1e-3)  # simple ratio
            })
    return results

# -------------------------------
# 🔹 Main simulation
# -------------------------------
if __name__ == "__main__":
    pages = generate_workload(n_pages=1000, hot_pages=50, cold_pages=950)
    algorithms = {"FIFO": fifo, "LRU": lru, "LFU": lfu}
    memory_sizes = range(5, 31, 5)  # frames from 5 to 30

    results = simulate_cost_benefit(pages, algorithms, memory_sizes)

    # -------------------------------
    # Plot Page Faults vs Memory
    # -------------------------------
    plt.figure(figsize=(10,6))
    for alg, data in results.items():
        faults = [d["faults"] for d in data]
        plt.plot(memory_sizes, faults, label=alg)
    plt.xlabel("Memory Frames")
    plt.ylabel("Page Faults")
    plt.title("Page Faults vs Memory for Different Algorithms")
    plt.legend()
    plt.grid(True)
    plt.show()

    # -------------------------------
    # Analyze cost-benefit
    # -------------------------------
    print("\n--- Cost-Benefit Analysis ---")
    for alg, data in results.items():
        for d in data:
            print(f"{alg}: Memory={d['memory']}, Faults={d['faults']}, CPU cycles={d['cpu_cycles']}, Cost-Benefit={d['cost_benefit']:.4f}")

    # -------------------------------
    # Determine Optimal Algorithm under constrained resources
    # -------------------------------
    # Assume constrained resources: small memory (<=10 frames)
    constrained_memory = [5, 10]
    optimal_alg = None
    best_cb = float('inf')  # lower cost-benefit ratio is better
    for alg, data in results.items():
        for d in data:
            if d["memory"] in constrained_memory:
                if d["cost_benefit"] < best_cb:
                    best_cb = d["cost_benefit"]
                    optimal_alg = alg
    print(f"\nOptimal Algorithm under constrained resources (<=10 frames): {optimal_alg}")