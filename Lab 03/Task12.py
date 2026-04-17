import random
from collections import deque, defaultdict

# -------------------------------
# 🔹 Workload generator
# -------------------------------
def generate_workload(n=500, hot_pages=10, cold_pages=40):
    pages = []
    for _ in range(n):
        if random.random() < 0.7:
            pages.append(random.randint(1, hot_pages))  # hot pages
        else:
            pages.append(random.randint(hot_pages + 1, hot_pages + cold_pages))  # cold pages
    return pages

# -------------------------------
# 🔹 Memory + TLB system
# -------------------------------
class MemorySystem:
    def __init__(self, mem_capacity, tlb_capacity):
        self.mem_capacity = mem_capacity
        self.tlb_capacity = tlb_capacity
        self.memory = deque()
        self.tlb = deque()
        self.freq = defaultdict(int)  # for LFU
        self.recent = {}  # for LRU

    def access_page(self, page, policy="LRU"):
        latency = 0

        # -------------------
        # TLB lookup
        # -------------------
        if page in self.tlb:
            latency += 1  # TLB hit
            if policy == "LRU":
                self.tlb.remove(page)
                self.tlb.append(page)
            return latency

        latency += 5  # TLB miss, access memory

        # -------------------
        # Memory lookup
        # -------------------
        if page in self.memory:
            latency += 1  # memory hit
        else:
            latency += 100  # page fault (disk access)

            # Evict if memory full
            if len(self.memory) == self.mem_capacity:
                if policy == "FIFO":
                    self.memory.popleft()  # FIFO eviction
                elif policy == "LRU":
                    victim = min(self.memory, key=lambda x: self.recent[x])
                    self.memory.remove(victim)
                elif policy == "LFU":
                    victim = min(self.memory, key=lambda x: self.freq[x])
                    self.memory.remove(victim)

            # Add new page
            self.memory.append(page)

        # -------------------
        # Update TLB (FIFO replacement)
        # -------------------
        if page not in self.tlb:
            if len(self.tlb) == self.tlb_capacity:
                self.tlb.popleft()
            self.tlb.append(page)

        # -------------------
        # Update policy metadata
        # -------------------
        self.recent[page] = random.randint(0, 10000)  # simulate recency
        self.freq[page] += 1

        return latency

# -------------------------------
# 🔹 Simulation function
# -------------------------------
def simulate_tlb_policy(pages, mem_capacity=10, tlb_capacity=5, policy="LRU"):
    mem_sys = MemorySystem(mem_capacity, tlb_capacity)
    total_latency = 0

    for p in pages:
        total_latency += mem_sys.access_page(p, policy)

    return total_latency

# -------------------------------
# 🔹 Run simulation
# -------------------------------
if __name__ == "__main__":
    pages = generate_workload(n=500, hot_pages=10, cold_pages=40)

    policies = ["FIFO", "LRU", "LFU"]
    results = {}

    for policy in policies:
        results[policy] = simulate_tlb_policy(
            pages, mem_capacity=10, tlb_capacity=5, policy=policy
        )

    print("\n--- Total Memory Access Latency ---")
    for policy, latency in results.items():
        print(f"{policy}: {latency}")