import random
from collections import defaultdict, deque

# Generate synthetic dataset
def generate_pages(n=1000, max_page=50):
    return [random.randint(0, max_page) for _ in range(n)]


# OPTIMAL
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


# LRU
def lru(pages, capacity):
    frame = []
    faults = 0

    for page in pages:
        if page not in frame:
            faults += 1
            if len(frame) == capacity:
                frame.pop(0)
        else:
            frame.remove(page)
        frame.append(page)
    return faults


# CLOCK
def clock(pages, capacity):
    frame = [None]*capacity
    ref = [0]*capacity
    pointer = 0
    faults = 0

    for page in pages:
        if page in frame:
            ref[frame.index(page)] = 1
            continue

        faults += 1
        while True:
            if ref[pointer] == 0:
                frame[pointer] = page
                ref[pointer] = 1
                pointer = (pointer + 1) % capacity
                break
            else:
                ref[pointer] = 0
                pointer = (pointer + 1) % capacity
    return faults


# APPROXIMATE OPT (Hybrid)
def approx_opt(pages, capacity):
    frame = []
    freq = defaultdict(int)
    recent = {}

    faults = 0

    for i, page in enumerate(pages):
        freq[page] += 1
        recent[page] = i

        if page not in frame:
            faults += 1
            if len(frame) < capacity:
                frame.append(page)
            else:
                # choose victim with least freq + least recent
                victim = min(frame, key=lambda x: (freq[x], recent[x]))
                frame.remove(victim)
                frame.append(page)

    return faults


# MAIN COMPARISON
pages = generate_pages(2000, 100)
capacity = 10

opt_faults = optimal(pages, capacity)
lru_faults = lru(pages, capacity)
clock_faults = clock(pages, capacity)
approx_faults = approx_opt(pages, capacity)

print("Optimal:", opt_faults)
print("Approx OPT:", approx_faults)
print("LRU:", lru_faults)
print("Clock:", clock_faults)

# Accuracy (closer to OPT is better)
def accuracy(opt, algo):
    return (opt / algo) * 100

print("\nAccuracy vs OPT:")
print("Approx OPT:", accuracy(opt_faults, approx_faults))
print("LRU:", accuracy(opt_faults, lru_faults))
print("Clock:", accuracy(opt_faults, clock_faults))