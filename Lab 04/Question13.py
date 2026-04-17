import random
from collections import defaultdict, deque

PAGES = 12
TRACE_LEN = 120
FRAME_SIZE = 4
WINDOW = 20

def generate_trace():
    trace = []
    hot = random.sample(range(PAGES), 3)

    for _ in range(TRACE_LEN):
        if random.random() < 0.8:
            trace.append(random.choice(hot))
        else:
            trace.append(random.randint(0, PAGES - 1))
    return trace


def lru(trace):
    frames = []
    last = {}
    faults = 0

    for i, p in enumerate(trace):
        if p not in frames:
            faults += 1
            if len(frames) < FRAME_SIZE:
                frames.append(p)
            else:
                victim = min(frames, key=lambda x: last.get(x, -1))
                frames.remove(victim)
                frames.append(p)
        last[p] = i

    return faults


def locality_adaptive(trace):
    frames = []
    recent = deque(maxlen=WINDOW)
    freq = defaultdict(int)
    faults = 0

    def victim():
        scores = {}
        for f in frames:
            recency = WINDOW - (recent.index(f) if f in recent else WINDOW)
            scores[f] = freq[f] + recency
        return min(scores, key=scores.get)

    for p in trace:
        recent.append(p)
        freq[p] += 1

        if p in frames:
            continue

        faults += 1

        if len(frames) < FRAME_SIZE:
            frames.append(p)
        else:
            v = victim()
            frames.remove(v)
            frames.append(p)

    return faults


trace = generate_trace()

print(len(trace))
print(lru(trace))
print(locality_adaptive(trace))