import random
from collections import deque, defaultdict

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
# 🔹 Predictive Page Replacement
# -------------------------------
def predictive_replacement(pages, capacity):
    memory = []
    faults = 0
    for i, p in enumerate(pages):
        if p in memory:
            continue
        faults += 1
        if len(memory) < capacity:
            memory.append(p)
        else:
            # Predict next use for each page in memory
            future_indices = []
            for m in memory:
                try:
                    idx = pages[i+1:].index(m)  # next access
                except ValueError:
                    idx = float('inf')  # not used again
                future_indices.append(idx)
            # Evict page with farthest future use
            victim_index = future_indices.index(max(future_indices))
            memory[victim_index] = p
    return faults

# -------------------------------
# 🔹 LRU Implementation
# -------------------------------
def lru(pages, capacity):
    memory = []
    faults = 0
    for p in pages:
        if p in memory:
            memory.remove(p)
        else:
            faults += 1
            if len(memory) == capacity:
                memory.pop(0)
        memory.append(p)
    return faults

# -------------------------------
# 🔹 Clock Algorithm
# -------------------------------
def clock(pages, capacity):
    memory = [None]*capacity
    ref_bit = [0]*capacity
    pointer = 0
    faults = 0

    for p in pages:
        if p in memory:
            ref_bit[memory.index(p)] = 1
        else:
            faults += 1
            while True:
                if ref_bit[pointer] == 0:
                    memory[pointer] = p
                    ref_bit[pointer] = 1
                    pointer = (pointer + 1) % capacity
                    break
                else:
                    ref_bit[pointer] = 0
                    pointer = (pointer + 1) % capacity
    return faults

# -------------------------------
# 🔹 Optimal (for comparison)
# -------------------------------
def optimal(pages, capacity):
    memory = []
    faults = 0
    for i, p in enumerate(pages):
        if p in memory:
            continue
        faults += 1
        if len(memory) < capacity:
            memory.append(p)
        else:
            future_indices = []
            for m in memory:
                try:
                    idx = pages[i+1:].index(m)
                except ValueError:
                    idx = float('inf')
                future_indices.append(idx)
            victim_index = future_indices.index(max(future_indices))
            memory[victim_index] = p
    return faults

# -------------------------------
# 🔹 Simulation
# -------------------------------
if __name__ == "__main__":
    pages = generate_workload(n_pages=500, hot_pages=10, cold_pages=40)
    capacity = 10

    faults_opt = optimal(pages, capacity)
    faults_pred = predictive_replacement(pages, capacity)
    faults_lru = lru(pages, capacity)
    faults_clock = clock(pages, capacity)

    print("\n--- Page Faults Comparison ---")
    print(f"Optimal: {faults_opt}")
    print(f"Predictive Heuristic: {faults_pred}")
    print(f"LRU: {faults_lru}")
    print(f"Clock: {faults_clock}")