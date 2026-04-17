import random
from collections import deque

# -------------------------------
# 🔹 Reference String Generators
# -------------------------------

# High Temporal Locality
def temporal_locality(n=1000, working_set=5):
    base = [random.randint(0, working_set) for _ in range(working_set)]
    pages = []
    for _ in range(n):
        if random.random() < 0.8:  # reuse
            pages.append(random.choice(base))
        else:
            pages.append(random.randint(0, 50))
    return pages


# High Spatial Locality
def spatial_locality(n=1000, max_page=50):
    pages = []
    i = random.randint(0, max_page - 10)
    while len(pages) < n:
        block = list(range(i, i + 5))
        pages.extend(block)
        i = random.randint(0, max_page - 10)
    return pages[:n]


# Random Reference
def random_reference(n=1000, max_page=50):
    return [random.randint(0, max_page) for _ in range(n)]


# -------------------------------
# 🔹 Algorithms
# -------------------------------

def fifo(pages, capacity):
    frame = deque()
    faults = 0
    for p in pages:
        if p not in frame:
            faults += 1
            if len(frame) == capacity:
                frame.popleft()
            frame.append(p)
    return faults


def lru(pages, capacity):
    frame = []
    faults = 0
    for p in pages:
        if p not in frame:
            faults += 1
            if len(frame) == capacity:
                frame.pop(0)
        else:
            frame.remove(p)
        frame.append(p)
    return faults


def optimal(pages, capacity):
    frame = []
    faults = 0
    for i in range(len(pages)):
        if pages[i] not in frame:
            faults += 1
            if len(frame) < capacity:
                frame.append(pages[i])
            else:
                future = []
                for f in frame:
                    if f in pages[i+1:]:
                        future.append(pages[i+1:].index(f))
                    else:
                        future.append(float('inf'))
                frame[future.index(max(future))] = pages[i]
    return faults


def clock(pages, capacity):
    frame = [None]*capacity
    ref = [0]*capacity
    pointer = 0
    faults = 0

    for p in pages:
        if p in frame:
            ref[frame.index(p)] = 1
            continue

        faults += 1
        while True:
            if ref[pointer] == 0:
                frame[pointer] = p
                ref[pointer] = 1
                pointer = (pointer + 1) % capacity
                break
            else:
                ref[pointer] = 0
                pointer = (pointer + 1) % capacity
    return faults


# -------------------------------
# 🔹 Simulation
# -------------------------------

def simulate():
    capacity = 10

    datasets = {
        "Temporal": temporal_locality(),
        "Spatial": spatial_locality(),
        "Random": random_reference()
    }

    for name, pages in datasets.items():
        print(f"\n{name} Locality:")
        print("FIFO:", fifo(pages, capacity))
        print("LRU:", lru(pages, capacity))
        print("Optimal:", optimal(pages, capacity))
        print("Clock:", clock(pages, capacity))


simulate()