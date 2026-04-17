from collections import deque

# FIFO
def fifo(pages, capacity):
    frame = deque()
    faults = 0

    for page in pages:
        if page not in frame:
            faults += 1
            if len(frame) == capacity:
                frame.popleft()
            frame.append(page)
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


# Optimal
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


# Clock (Second Chance variant)
def clock(pages, capacity):
    frame = [None] * capacity
    ref = [0] * capacity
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


# NRU
def nru(pages, capacity):
    frame = []
    ref = {}
    faults = 0

    for page in pages:
        if page not in frame:
            faults += 1
            if len(frame) < capacity:
                frame.append(page)
            else:
                for f in frame:
                    if ref.get(f, 0) == 0:
                        frame.remove(f)
                        break
                else:
                    frame.pop(0)
                frame.append(page)
        ref[page] = 1

    return faults


# Second Chance (explicit)
def second_chance(pages, capacity):
    frame = []
    ref = []
    pointer = 0
    faults = 0

    while len(frame) < capacity:
        frame.append(None)
        ref.append(0)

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


# Test
pages = [7, 0, 1, 2, 0, 3, 0, 4, 2, 3, 0, 3, 2]
capacity = 3

print("FIFO:", fifo(pages, capacity))
print("LRU:", lru(pages, capacity))
print("Optimal:", optimal(pages, capacity))
print("Clock:", clock(pages, capacity))
print("NRU:", nru(pages, capacity))
print("Second Chance:", second_chance(pages, capacity))