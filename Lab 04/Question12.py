import random

PAGES = 8
TRACE_LEN = 25

def generate_trace():
    return [random.randint(0, PAGES - 1) for _ in range(TRACE_LEN)]

def fifo_faults(trace, frames):
    memory = []
    queue = []
    faults = 0

    for p in trace:
        if p not in memory:
            faults += 1
            if len(memory) < frames:
                memory.append(p)
                queue.append(p)
            else:
                old = queue.pop(0)
                memory.remove(old)
                memory.append(p)
                queue.append(p)

    return faults

trace = generate_trace()

f2 = fifo_faults(trace, 2)
f3 = fifo_faults(trace, 3)
f4 = fifo_faults(trace, 4)
f5 = fifo_faults(trace, 5)

print(trace)
print(f2)
print(f3)
print(f4)
print(f5)