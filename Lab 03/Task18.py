import random
from collections import defaultdict
import matplotlib.pyplot as plt

# -------------------------------
# 🔹 Workload generator per VM
# -------------------------------
def generate_vm_workload(vm_id, n_pages=500, hot_pages=30, cold_pages=70):
    pages = []
    for _ in range(n_pages):
        if random.random() < 0.7:
            pages.append(random.randint(1, hot_pages))
        else:
            pages.append(random.randint(hot_pages + 1, hot_pages + cold_pages))
    return pages

# -------------------------------
# 🔹 Dynamic Hybrid LRU+LFU
# -------------------------------
class ScalableHybridPolicy:
    def __init__(self, capacity):
        self.capacity = capacity
        self.memory = {}
        self.freq = defaultdict(int)
        self.recent = {}

    def access(self, page, step):
        self.freq[page] += 1
        self.recent[page] = step
        if page in self.memory:
            return False  # hit
        else:
            if len(self.memory) >= self.capacity:
                # Hybrid score = freq + age
                scores = {p: self.freq[p] + (step - self.recent[p]) for p in self.memory}
                victim = max(scores, key=scores.get)
                del self.memory[victim]
            self.memory[page] = True
            return True  # page fault

# -------------------------------
# 🔹 Simulation for multiple VMs
# -------------------------------
def simulate_vm_page_faults(vm_workloads, capacities):
    results = {vm_id: [] for vm_id in range(len(vm_workloads))}
    for cap in capacities:
        for vm_id, pages in enumerate(vm_workloads):
            policy = ScalableHybridPolicy(cap)
            faults = 0
            for step, p in enumerate(pages):
                if policy.access(p, step):
                    faults += 1
            results[vm_id].append((cap, faults))
    return results

# -------------------------------
# 🔹 Main simulation
# -------------------------------
if __name__ == "__main__":
    n_vms = 3
    capacities = [10, 15, 20, 25, 30]  # variable guest memory
    vm_workloads = [generate_vm_workload(vm) for vm in range(n_vms)]

    results = simulate_vm_page_faults(vm_workloads, capacities)

    # -------------------------------
    # Plot page faults vs memory allocation per VM
    # -------------------------------
    plt.figure(figsize=(10,6))
    for vm_id, data in results.items():
        mem_sizes, faults = zip(*data)
        plt.plot(mem_sizes, faults, marker='o', label=f"VM {vm_id}")
    plt.xlabel("Guest Memory Allocation (Frames)")
    plt.ylabel("Page Faults")
    plt.title("Scalable Hybrid Page Replacement for Virtualized VMs")
    plt.legend()
    plt.grid(True)
    plt.show()

    # -------------------------------
    # Print results table
    # -------------------------------
    print("\n--- Page Faults per VM ---")
    for vm_id, data in results.items():
        print(f"\nVM {vm_id}:")
        for mem, faults in data:
            print(f"Memory={mem} frames, Page Faults={faults}")