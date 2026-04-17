import random
from collections import defaultdict, deque

# -------------------------------
# 🔹 Workload Generator
# -------------------------------
def generate_workload(n=2000):
    pages = []
    for _ in range(n):
        r = random.random()
        if r < 0.5:  # temporal locality
            pages.append(random.randint(1, 10))
        elif r < 0.8:  # frequency-heavy
            pages.append(random.choice([1, 2, 3, 4]))
        else:  # random
            pages.append(random.randint(50, 100))
    return pages


# -------------------------------
# 🔹 Adaptive Algorithm
# -------------------------------
def adaptive_policy(pages, capacity):
    frame = []
    freq = defaultdict(int)
    recent = {}
    fifo_queue = deque()

    faults = 0

    for i, p in enumerate(pages):
        freq[p] += 1
        recent[p] = i

        # -------------------
        # 🔹 Detect conditions
        # -------------------

        # Memory pressure (frame full)
        memory_pressure = len(frame) == capacity

        # Frequency dominance
        high_freq = freq[p] > 5

        # -------------------
        # 🔹 HIT case
        # -------------------
        if p in frame:
            continue

        faults += 1

        if len(frame) < capacity:
            frame.append(p)
            fifo_queue.append(p)
            continue

        # -------------------
        # 🔹 Select strategy
        # -------------------
        if memory_pressure and not high_freq:
            # FIFO
            victim = fifo_queue.popleft()
        elif high_freq:
            # LFU
            victim = min(frame, key=lambda x: freq[x])
        else:
            # LRU
            victim = min(frame, key=lambda x: recent[x])

        frame.remove(victim)
        frame.append(p)

        # update FIFO queue
        fifo_queue.append(p)
        if victim in fifo_queue:
            fifo_queue.remove(victim)

    return faults


# -------------------------------
# 🔹 Baseline Algorithms
# -------------------------------
def lru(pages, capacity):
    frame = []
    faults = 0
    for i, p in enumerate(pages):
        if p not in frame:
            faults += 1
            if len(frame) == capacity:
                frame.pop(0)
        else:
            frame.remove(p)
        frame.append(p)
    return faults


def lfu(pages, capacity):
    frame = []
    freq = defaultdict(int)
    faults = 0
    for p in pages:
        freq[p] += 1
        if p not in frame:
            faults += 1
            if len(frame) == capacity:
                victim = min(frame, key=lambda x: freq[x])
                frame.remove(victim)
            frame.append(p)
    return faults


def fifo(pages, capacity):
    q = deque()
    faults = 0
    for p in pages:
        if p not in q:
            faults += 1
            if len(q) == capacity:
                q.popleft()
            q.append(p)
    return faults


# -------------------------------
# 🔹 Simulation
# -------------------------------
pages = generate_workload()
capacity = 10

res = {
    "FIFO": fifo(pages, capacity),
    "LRU": lru(pages, capacity),
    "LFU": lfu(pages, capacity),
    "Adaptive": adaptive_policy(pages, capacity)
}

for k, v in res.items():
    print(f"{k}: {v}")