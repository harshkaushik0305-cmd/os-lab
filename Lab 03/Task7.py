import random

# -------------------------------
# 🔹 Generate workload
# -------------------------------
def generate_pages(n=2000, max_page=50):
    return [random.randint(0, max_page) for _ in range(n)]


# -------------------------------
# 🔹 Standard LRU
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
# 🔹 Aging Algorithm (Approx LRU)
# -------------------------------
def aging_lru(pages, capacity, bits=8):
    frame = []
    counters = {}
    R = {}
    faults = 0

    for p in pages:
        # Shift counters (aging step)
        for page in frame:
            counters[page] >>= 1
            counters[page] |= (R.get(page, 0) << (bits - 1))
            R[page] = 0

        if p in frame:
            R[p] = 1
        else:
            faults += 1
            if len(frame) < capacity:
                frame.append(p)
                counters[p] = 0
            else:
                # Replace smallest counter
                victim = min(frame, key=lambda x: counters[x])
                frame.remove(victim)
                del counters[victim]

                frame.append(p)
                counters[p] = 0

            R[p] = 1

    return faults


# -------------------------------
# 🔹 Simulation
# -------------------------------
pages = generate_pages()
capacity = 10

lru_faults = lru(pages, capacity)
aging_faults = aging_lru(pages, capacity)

print("LRU Faults:", lru_faults)
print("Aging LRU Faults:", aging_faults)

accuracy = (lru_faults / aging_faults) * 100
print("Approximation Accuracy (%):", accuracy)