import random
from collections import defaultdict

# -------------------------------
# 🔹 Workload (frequent reuse)
# -------------------------------
def frequent_reuse(n=2000):
    hot = [1, 2, 3, 4, 5]
    cold = list(range(100, 150))
    pages = []

    for _ in range(n):
        if random.random() < 0.8:  # 80% hot
            pages.append(random.choice(hot))
        else:
            pages.append(random.choice(cold))
    return pages


# -------------------------------
# 🔹 LRU
# -------------------------------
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


# -------------------------------
# 🔹 LFU
# -------------------------------
def lfu(pages, capacity):
    frame = []
    freq = defaultdict(int)
    faults = 0

    for p in pages:
        freq[p] += 1

        if p not in frame:
            faults += 1
            if len(frame) < capacity:
                frame.append(p)
            else:
                # remove least frequently used
                victim = min(frame, key=lambda x: freq[x])
                frame.remove(victim)
                frame.append(p)

    return faults


# -------------------------------
# 🔹 Hybrid (LRU + LFU)
# -------------------------------
def hybrid(pages, capacity):
    frame = []
    freq = defaultdict(int)
    recent = {}
    faults = 0

    for i, p in enumerate(pages):
        freq[p] += 1
        recent[p] = i

        if p not in frame:
            faults += 1
            if len(frame) < capacity:
                frame.append(p)
            else:
                # combine frequency + recency
                victim = min(frame, key=lambda x: (freq[x], recent[x]))
                frame.remove(victim)
                frame.append(p)

    return faults


# -------------------------------
# 🔹 Simulation
# -------------------------------
pages = frequent_reuse()
capacity = 10

lru_faults = lru(pages, capacity)
lfu_faults = lfu(pages, capacity)
hybrid_faults = hybrid(pages, capacity)

print("LRU Faults:", lru_faults)
print("LFU Faults:", lfu_faults)
print("Hybrid Faults:", hybrid_faults)