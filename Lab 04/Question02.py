import random

# Memory model (fixed size)
MEMORY_SIZE = 1000

memory = []  # list of blocks: {start, size, allocated, requested}
faults = 0


def init_memory():
    global memory
    memory = [{"start": 0, "size": MEMORY_SIZE, "allocated": False, "requested": 0}]


def allocate(request_size):
    global faults

    # First Fit strategy
    for block in memory:
        if not block["allocated"] and block["size"] >= request_size:

            remaining = block["size"] - request_size

            # Allocate block
            block["allocated"] = True
            block["requested"] = request_size

            # Split if extra space remains
            if remaining > 0:
                new_block = {
                    "start": block["start"] + request_size,
                    "size": remaining,
                    "allocated": False,
                    "requested": 0
                }
                block["size"] = request_size
                memory.insert(memory.index(block) + 1, new_block)

            return True

    # Allocation failed → possible external fragmentation
    faults += 1
    return False


def deallocate():
    # randomly free an allocated block
    allocated_blocks = [b for b in memory if b["allocated"]]

    if not allocated_blocks:
        return

    block = random.choice(allocated_blocks)
    block["allocated"] = False
    block["requested"] = 0

    merge_free_blocks()


def merge_free_blocks():
    global memory
    i = 0
    while i < len(memory) - 1:
        if not memory[i]["allocated"] and not memory[i + 1]["allocated"]:
            memory[i]["size"] += memory[i + 1]["size"]
            del memory[i + 1]
        else:
            i += 1


def compute_metrics():
    total_internal = 0
    total_allocated = 0
    total_free = 0
    largest_free = 0

    for block in memory:
        if block["allocated"]:
            total_allocated += block["size"]
            total_internal += (block["size"] - block["requested"])
        else:
            total_free += block["size"]
            largest_free = max(largest_free, block["size"])

    # Fragmentation metrics
    internal_frag_ratio = total_internal / MEMORY_SIZE

    external_frag_ratio = 0
    if total_free > 0:
        external_frag_ratio = (total_free - largest_free) / total_free

    utilization = total_allocated / MEMORY_SIZE

    return {
        "internal_frag": internal_frag_ratio,
        "external_frag": external_frag_ratio,
        "utilization": utilization,
        "free_memory": total_free,
        "largest_free_block": largest_free
    }


def simulate(workload):
    init_memory()

    history = []

    for op, size in workload:
        if op == "alloc":
            allocate(size)
        else:
            deallocate()

        metrics = compute_metrics()
        history.append(metrics)

    return history


# Example workload pattern
workload = []

# Mixed workload (alloc + free)
for _ in range(50):
    if random.random() < 0.7:
        workload.append(("alloc", random.randint(10, 200)))
    else:
        workload.append(("free", 0))

results = simulate(workload)

# Print final metrics
final = results[-1]

print("=== Final Metrics ===")
print(f"Internal Fragmentation: {final['internal_frag']:.3f}")
print(f"External Fragmentation: {final['external_frag']:.3f}")
print(f"Memory Utilization: {final['utilization']:.3f}")
print(f"Allocation Failures: {faults}")