import matplotlib.pyplot as plt

# Reference string known to show Belady's anomaly
reference_string = [1,2,3,4,1,2,5,1,2,3,4,5]


# ---------------- FIFO ----------------
def fifo(pages, frames):
    memory = []
    queue = []
    faults = 0

    for page in pages:
        if page not in memory:
            faults += 1

            if len(memory) < frames:
                memory.append(page)
                queue.append(page)
            else:
                old = queue.pop(0)
                memory.remove(old)
                memory.append(page)
                queue.append(page)

    return faults


# ---------------- LRU ----------------
def lru(pages, frames):
    memory = []
    recent = []
    faults = 0

    for page in pages:
        if page not in memory:
            faults += 1

            if len(memory) < frames:
                memory.append(page)
            else:
                lru_page = recent.pop(0)
                memory.remove(lru_page)
                memory.append(page)

        if page in recent:
            recent.remove(page)

        recent.append(page)

    return faults


# ---------------- Optimal ----------------
def optimal(pages, frames):
    memory = []
    faults = 0

    for i in range(len(pages)):
        page = pages[i]

        if page not in memory:
            faults += 1

            if len(memory) < frames:
                memory.append(page)
            else:
                future = pages[i+1:]
                index_list = []

                for m in memory:
                    if m in future:
                        index_list.append(future.index(m))
                    else:
                        index_list.append(float('inf'))

                replace_index = index_list.index(max(index_list))
                memory[replace_index] = page

    return faults


# ---------------- Frame Size Analysis ----------------
frame_sizes = [1,2,3,4,5,6]

fifo_faults = []
lru_faults = []
optimal_faults = []

for f in frame_sizes:
    fifo_faults.append(fifo(reference_string, f))
    lru_faults.append(lru(reference_string, f))
    optimal_faults.append(optimal(reference_string, f))


# Plot page faults vs frame size
plt.figure()

plt.plot(frame_sizes, fifo_faults, marker='o', label="FIFO")
plt.plot(frame_sizes, lru_faults, marker='s', label="LRU")
plt.plot(frame_sizes, optimal_faults, marker='^', label="Optimal")

plt.xlabel("Number of Frames")
plt.ylabel("Page Faults")
plt.title("Page Faults vs Frame Size")
plt.legend()
plt.grid(True)

plt.show()


# ---------------- Page Size Analysis ----------------
logical_addresses = [10,21,35,44,12,9,50,61,33]

page_sizes = [2,4,8,16]

print("\nPage Size Analysis")

for size in page_sizes:

    pages = [addr // size for addr in logical_addresses]

    faults = fifo(pages,3)

    print("Page Size:",size,"Page Faults:",faults)


# ---------------- Belady's Anomaly Check ----------------
print("\nBelady's Anomaly Observation (FIFO)")

for f in frame_sizes:
    print("Frames:",f,"Faults:",fifo(reference_string,f))


# ---------------- Algorithm Discussion ----------------
print("\nPerformance Discussion:")
print("1. Optimal gives minimum page faults because it uses future knowledge.")
print("2. LRU performs close to optimal because it uses recent usage patterns.")
print("3. FIFO may show Belady's anomaly where more frames cause more faults.")
print("4. Increasing frames generally reduces faults for LRU and Optimal.")
print("5. Page size changes how logical addresses map to pages.")