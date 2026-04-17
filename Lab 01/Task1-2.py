import matplotlib.pyplot as plt

# Page reference sequence
reference_string = [7, 0, 1, 2, 0, 3, 0, 4, 2, 3, 0, 3, 2]

# FIFO Algorithm
def fifo(pages, capacity):
    frames = []
    queue = []
    faults = 0

    for page in pages:
        if page not in frames:
            faults += 1

            if len(frames) < capacity:
                frames.append(page)
                queue.append(page)
            else:
                oldest = queue.pop(0)
                frames.remove(oldest)

                frames.append(page)
                queue.append(page)

    return faults


# LRU Algorithm
def lru(pages, capacity):
    frames = []
    recent = []
    faults = 0

    for page in pages:
        if page not in frames:
            faults += 1

            if len(frames) < capacity:
                frames.append(page)
            else:
                lru_page = recent.pop(0)
                frames.remove(lru_page)
                frames.append(page)

        if page in recent:
            recent.remove(page)

        recent.append(page)

    return faults


# Optimal Algorithm
def optimal(pages, capacity):
    frames = []
    faults = 0

    for i in range(len(pages)):
        page = pages[i]

        if page not in frames:
            faults += 1

            if len(frames) < capacity:
                frames.append(page)
            else:
                future = pages[i+1:]
                index_list = []

                for f in frames:
                    if f in future:
                        index_list.append(future.index(f))
                    else:
                        index_list.append(float('inf'))

                replace_index = index_list.index(max(index_list))
                frames[replace_index] = page

    return faults


# Frame sizes to test
frame_sizes = [1, 2, 3, 4, 5]

fifo_faults = []
lru_faults = []
optimal_faults = []

for size in frame_sizes:
    fifo_faults.append(fifo(reference_string, size))
    lru_faults.append(lru(reference_string, size))
    optimal_faults.append(optimal(reference_string, size))


# Plotting results
plt.plot(frame_sizes, fifo_faults, marker='o', label="FIFO")
plt.plot(frame_sizes, lru_faults, marker='s', label="LRU")
plt.plot(frame_sizes, optimal_faults, marker='^', label="Optimal")

plt.xlabel("Number of Frames")
plt.ylabel("Page Faults")
plt.title("Page Faults vs Frame Size")
plt.legend()
plt.grid(True)

plt.show()