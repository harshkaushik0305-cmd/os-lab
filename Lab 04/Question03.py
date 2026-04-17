import random
import time

MEMORY_SIZE = 1000
OPERATIONS = 100

# ---------------- FIXED PARTITIONING ---------------- #

def init_fixed(partition_size):
    num_partitions = MEMORY_SIZE // partition_size
    return [{"free": True, "size": partition_size, "req": 0} for _ in range(num_partitions)]


def fixed_allocate(memory, request):
    for block in memory:
        if block["free"] and block["size"] >= request:
            block["free"] = False
            block["req"] = request
            return True
    return False


def fixed_deallocate(memory):
    allocated = [b for b in memory if not b["free"]]
    if allocated:
        block = random.choice(allocated)
        block["free"] = True
        block["req"] = 0


def fixed_metrics(memory):
    internal = 0
    used = 0

    for b in memory:
        if not b["free"]:
            used += b["size"]
            internal += (b["size"] - b["req"])

    utilization = used / MEMORY_SIZE
    internal_ratio = internal / MEMORY_SIZE

    return utilization, internal_ratio


# ---------------- VARIABLE PARTITIONING ---------------- #

def init_variable():
    return [{"size": MEMORY_SIZE, "free": True, "req": 0}]


def allocate_first_fit(memory, request):
    for i, b in enumerate(memory):
        if b["free"] and b["size"] >= request:
            remaining = b["size"] - request
            b["free"] = False
            b["req"] = request
            b["size"] = request

            if remaining > 0:
                memory.insert(i + 1, {"size": remaining, "free": True, "req": 0})
            return True
    return False


def allocate_best_fit(memory, request):
    best_index = -1
    best_size = float('inf')

    for i, b in enumerate(memory):
        if b["free"] and b["size"] >= request and b["size"] < best_size:
            best_size = b["size"]
            best_index = i

    if best_index == -1:
        return False

    b = memory[best_index]
    remaining = b["size"] - request
    b["free"] = False
    b["req"] = request
    b["size"] = request

    if remaining > 0:
        memory.insert(best_index + 1, {"size": remaining, "free": True, "req": 0})

    return True


def merge(memory):
    i = 0
    while i < len(memory) - 1:
        if memory[i]["free"] and memory[i + 1]["free"]:
            memory[i]["size"] += memory[i + 1]["size"]
            del memory[i + 1]
        else:
            i += 1


def variable_deallocate(memory):
    allocated = [b for b in memory if not b["free"]]
    if allocated:
        b = random.choice(allocated)
        b["free"] = True
        b["req"] = 0
        merge(memory)


def variable_metrics(memory):
    internal = 0
    free = 0
    largest = 0
    used = 0

    for b in memory:
        if b["free"]:
            free += b["size"]
            largest = max(largest, b["size"])
        else:
            used += b["size"]
            internal += (b["size"] - b["req"])

    external = 0
    if free > 0:
        external = (free - largest) / free

    utilization = used / MEMORY_SIZE

    return utilization, internal / MEMORY_SIZE, external

def run_simulation():
    fixed_mem = init_fixed(100)
    var_ff = init_variable()
    var_bf = init_variable()

    fixed_success = ff_success = bf_success = 0

    start_ff = start_bf = 0
    time_ff = time_bf = 0

    for _ in range(OPERATIONS):
        req = random.randint(10, 200)

        if random.random() < 0.7:  # allocate
            if fixed_allocate(fixed_mem, req):
                fixed_success += 1

            t1 = time.perf_counter()
            if allocate_first_fit(var_ff, req):
                ff_success += 1
            time_ff += time.perf_counter() - t1

            t2 = time.perf_counter()
            if allocate_best_fit(var_bf, req):
                bf_success += 1
            time_bf += time.perf_counter() - t2

        else:  # free
            fixed_deallocate(fixed_mem)
            variable_deallocate(var_ff)
            variable_deallocate(var_bf)

    # Metrics
    f_util, f_int = fixed_metrics(fixed_mem)
    ff_util, ff_int, ff_ext = variable_metrics(var_ff)
    bf_util, bf_int, bf_ext = variable_metrics(var_bf)

    print("=== RESULTS ===")

    print("\n[Fixed Partitioning]")
    print("Throughput:", fixed_success)
    print("Utilization:", round(f_util, 3))
    print("Internal Frag:", round(f_int, 3))

    print("\n[First Fit]")
    print("Throughput:", ff_success)
    print("Utilization:", round(ff_util, 3))
    print("Internal Frag:", round(ff_int, 3))
    print("External Frag:", round(ff_ext, 3))
    print("Time:", round(time_ff, 6))

    print("\n[Best Fit]")
    print("Throughput:", bf_success)
    print("Utilization:", round(bf_util, 3))
    print("Internal Frag:", round(bf_int, 3))
    print("External Frag:", round(bf_ext, 3))
    print("Time:", round(time_bf, 6))


if __name__ == "__main__":
    run_simulation()