import time

# Global state
current_process = None
fault_log = []
context_switch_time = 0


def context_switch(process):
    global current_process, context_switch_time

    start = time.perf_counter()

    current_process = process  # Load base + limit

    end = time.perf_counter()
    overhead = end - start
    context_switch_time += overhead

    print(f"[Context Switch] PID={process['pid']} | Overhead={overhead:.8f}s")


def translate(logical_address):
    global current_process, fault_log

    if current_process is None:
        raise Exception("No process loaded")

    base = current_process['base']
    limit = current_process['limit']
    pid = current_process['pid']

    # Protection check (ZERO tolerance)
    if logical_address < 0 or logical_address >= limit:
        fault_msg = (
            f"[FAULT] PID={pid} | Illegal Access: "
            f"LA={logical_address}, Limit={limit}"
        )
        fault_log.append(fault_msg)
        print(fault_msg)
        raise Exception("Protection Fault")

    # Dynamic relocation
    physical_address = base + logical_address
    print(f"[OK] PID={pid} | LA={logical_address} -> PA={physical_address}")

    return physical_address


def show_fault_log():
    print("\n=== Protection Fault Log ===")
    for log in fault_log:
        print(log)


def show_stats():
    print("\n=== Simulator Stats ===")
    print(f"Total Context Switch Overhead: {context_switch_time:.8f}s")
    print(f"Total Faults: {len(fault_log)}")



# Define processes
p1 = {"pid": 1, "base": 1000, "limit": 500}
p2 = {"pid": 2, "base": 2000, "limit": 300}

context_switch(p1)

translate(100)

try:
    translate(600)
except:
    pass

context_switch(p2)

translate(250)

try:
    translate(-10)
except:
    pass

show_fault_log()
show_stats()