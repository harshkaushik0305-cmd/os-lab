import random

FRAME_SIZE = 4
TRACE_LEN = 30
PAGES = 10


def generate_trace():
    return [random.randint(0, PAGES - 1) for _ in range(TRACE_LEN)]


def fifo(trace):
    frames = []
    queue = []
    faults = 0

    for p in trace:
        if p not in frames:
            faults += 1
            if len(frames) < FRAME_SIZE:
                frames.append(p)
                queue.append(p)
            else:
                old = queue.pop(0)
                frames.remove(old)
                frames.append(p)
                queue.append(p)
    return faults


def lru(trace):
    frames = []
    last_used = {}
    faults = 0

    for i, p in enumerate(trace):
        if p not in frames:
            faults += 1
            if len(frames) < FRAME_SIZE:
                frames.append(p)
            else:
                lru_page = min(frames, key=lambda x: last_used.get(x, -1))
                frames.remove(lru_page)
                frames.append(p)
        last_used[p] = i

    return faults


def optimal(trace):
    frames = []
    faults = 0

    for i, p in enumerate(trace):
        if p not in frames:
            faults += 1
            if len(frames) < FRAME_SIZE:
                frames.append(p)
            else:
                farthest = -1
                victim = None

                for f in frames:
                    if f not in trace[i + 1:]:
                        victim = f
                        break

                    nxt = trace[i + 1:].index(f)
                    if nxt > farthest:
                        farthest = nxt
                        victim = f

                frames.remove(victim)
                frames.append(p)

    return faults


def clock(trace):
    frames = [None] * FRAME_SIZE
    ref = [0] * FRAME_SIZE
    pointer = 0
    faults = 0

    for p in trace:
        if p in frames:
            ref[frames.index(p)] = 1
        else:
            faults += 1

            while ref[pointer] == 1:
                ref[pointer] = 0
                pointer = (pointer + 1) % FRAME_SIZE

            frames[pointer] = p
            ref[pointer] = 1
            pointer = (pointer + 1) % FRAME_SIZE

    return faults


trace = generate_trace()

print(len(trace))
print(fifo(trace))
print(lru(trace))
print(optimal(trace))
print(clock(trace))