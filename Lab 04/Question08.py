id="tloc1"
import random
from collections import defaultdict, deque

PAGE_SIZE = 256
NUM_PAGES = 64

TRACE_SIZE = 2000
WINDOW = 50

def get_page(addr):
    return addr // PAGE_SIZE

def generate_trace():
    trace = []
    hot_regions = [random.randint(0, NUM_PAGES - 5) for _ in range(5)]

    for _ in range(TRACE_SIZE):
        if random.random() < 0.75:
            base = random.choice(hot_regions)
            addr = base * PAGE_SIZE + random.randint(0, PAGE_SIZE - 1)
        else:
            addr = random.randint(0, NUM_PAGES * PAGE_SIZE - 1)
        trace.append(addr)

    return trace

def temporal_locality(trace):
    last_seen = {}
    reuse_dist = []

    for i, addr in enumerate(trace):
        page = get_page(addr)
        if page in last_seen:
            reuse_dist.append(i - last_seen[page])
        last_seen[page] = i

    avg_reuse = sum(reuse_dist) / len(reuse_dist) if reuse_dist else 0
    return avg_reuse

def spatial_locality(trace):
    transitions = defaultdict(int)

    for i in range(len(trace) - 1):
        p1 = get_page(trace[i])
        p2 = get_page(trace[i + 1])
        transitions[(p1, p2)] += 1

    top = sorted(transitions.items(), key=lambda x: x[1], reverse=True)[:10]
    return top

def hot_pages(trace):
    freq = defaultdict(int)
    for addr in trace:
        freq[get_page(addr)] += 1

    sorted_pages = sorted(freq.items(), key=lambda x: x[1], reverse=True)
    return sorted_pages[:10]

def sliding_window_hotspots(trace):
    window = deque(maxlen=WINDOW)
    hotspot_scores = defaultdict(int)

    for addr in trace:
        window.append(get_page(addr))
        for p in window:
            hotspot_scores[p] += 1

    return sorted(hotspot_scores.items(), key=lambda x: x[1], reverse=True)[:10]

def run():
    trace = generate_trace()

    print(len(trace))
    print(temporal_locality(trace))
    print(spatial_locality(trace))
    print(hot_pages(trace))
    print(sliding_window_hotspots(trace))

run()
