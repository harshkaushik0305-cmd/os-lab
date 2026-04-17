import random
from collections import deque, defaultdict

# -------------------------------
# 🔹 Memory Levels
# -------------------------------
class MemoryLevel:
    def __init__(self, name, capacity, access_cost):
        self.name = name
        self.capacity = capacity
        self.access_cost = access_cost
        self.frame = deque()  # For FIFO simplicity
        self.freq = defaultdict(int)  # For LFU if needed

# -------------------------------
# 🔹 Workload
# -------------------------------
def generate_workload(n=500, max_pages=50):
    pages = []
    for _ in range(n):
        r = random.random()
        if r < 0.5:
            pages.append(random.randint(1, 10))  # hot pages
        else:
            pages.append(random.randint(20, 50)) # cold pages
    return pages

# -------------------------------
# 🔹 Multi-level replacement
# -------------------------------
def multi_level_sim(pages, L1, L2, policy="LRU"):
    total_cost = 0

    for p in pages:
        # -------------------
        # Check L1 Cache
        # -------------------
        if p in L1.frame:
            total_cost += L1.access_cost
            if policy == "LRU":
                L1.frame.remove(p)
                L1.frame.append(p)
            continue

        # -------------------
        # Check L2 Main Memory
        # -------------------
        if p in L2.frame:
            total_cost += L2.access_cost
            # Bring to L1
            if len(L1.frame) == L1.capacity:
                L1.frame.popleft()
            L1.frame.append(p)

            if policy == "LRU":
                L2.frame.remove(p)
                L2.frame.append(p)
            continue

        # -------------------
        # Page on Disk
        # -------------------
        total_cost += 100  # disk cost
        # Load into L2
        if len(L2.frame) == L2.capacity:
            L2.frame.popleft()
        L2.frame.append(p)
        # Load into L1
        if len(L1.frame) == L1.capacity:
            L1.frame.popleft()
        L1.frame.append(p)

    return total_cost

# -------------------------------
# 🔹 Simulation Setup
# -------------------------------
pages = generate_workload()
L1 = MemoryLevel("L1 Cache", capacity=5, access_cost=1)
L2 = MemoryLevel("Main Memory", capacity=10, access_cost=10)

# Simulate for different policies
total_cost_LRU = multi_level_sim(pages, L1, L2, policy="LRU")

# Reset frames for FIFO simulation
L1.frame.clear()
L2.frame.clear()
total_cost_FIFO = multi_level_sim(pages, L1, L2, policy="FIFO")

print("Total access cost (LRU):", total_cost_LRU)
print("Total access cost (FIFO):", total_cost_FIFO)