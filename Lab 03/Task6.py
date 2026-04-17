import random

# -------------------------------
# 🔹 Generate workload
# -------------------------------
def generate_pages(n=2000, max_page=50):
    return [random.randint(0, max_page) for _ in range(n)]


# -------------------------------
# 🔹 NRU with refresh interval
# -------------------------------
def nru_refresh(pages, capacity, refresh_interval):
    frame = []
    R = {}  # reference bit
    M = {}  # modified bit (simulated)
    faults = 0

    for i, page in enumerate(pages):
        # Refresh R bits periodically
        if i % refresh_interval == 0:
            for p in R:
                R[p] = 0

        if page in frame:
            R[page] = 1
            continue

        faults += 1

        if len(frame) < capacity:
            frame.append(page)
        else:
            # classify pages into 4 classes
            classes = {0: [], 1: [], 2: [], 3: []}

            for p in frame:
                cls = 2 * R.get(p, 0) + M.get(p, 0)
                classes[cls].append(p)

            # pick from lowest class
            for c in range(4):
                if classes[c]:
                    victim = classes[c][0]
                    break

            frame.remove(victim)
            frame.append(page)

        R[page] = 1
        M[page] = random.randint(0, 1)  # simulate writes

    return faults


# -------------------------------
# 🔹 Experiment
# -------------------------------
pages = generate_pages()
capacity = 10

intervals = [1, 5, 10, 20, 50, 100, 200]
results = {}

for interval in intervals:
    faults = nru_refresh(pages, capacity, interval)
    results[interval] = faults

# Print results
print("Refresh Interval vs Page Faults:")
for k, v in results.items():
    print(f"Interval {k}: {v}")