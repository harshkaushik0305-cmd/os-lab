import random

PAGE_SIZE = 256
NUM_PAGES = 50
TOTAL_FRAMES = 20
WINDOW = 20
MIN_FRAMES = 1

page_table = [-1] * NUM_PAGES
frames = []
frame_owner = []

access_history = []
page_faults = 0
access_count = 0

def get_page(addr):
    return addr // PAGE_SIZE

def working_set():
    ws = set(access_history[-WINDOW:])
    return ws

def adjust_frames():
    global frames, frame_owner
    ws = working_set()
    required = max(len(ws), MIN_FRAMES)

    while len(frames) > required:
        idx = random.randint(0, len(frames) - 1)
        old_page = frame_owner[idx]
        page_table[old_page] = -1
        del frames[idx]
        del frame_owner[idx]

    while len(frames) < required and len(frames) < TOTAL_FRAMES:
        frames.append(None)
        frame_owner.append(None)

def allocate(page):
    global page_faults
    page_faults += 1

    for i in range(len(frames)):
        if frame_owner[i] is None:
            frame_owner[i] = page
            page_table[page] = i
            return

    victim = random.randint(0, len(frames) - 1)
    old = frame_owner[victim]
    page_table[old] = -1
    frame_owner[victim] = page
    page_table[page] = victim

def access(addr):
    global access_count
    access_count += 1

    page = get_page(addr)
    access_history.append(page)

    adjust_frames()

    if page_table[page] == -1:
        allocate(page)

def simulate(n):
    for _ in range(n):
        if random.random() < 0.8:
            base = random.randint(0, 10)
            addr = base * PAGE_SIZE + random.randint(0, PAGE_SIZE - 1)
        else:
            addr = random.randint(0, NUM_PAGES * PAGE_SIZE - 1)
        access(addr)

def results():
    fault_rate = page_faults / access_count if access_count else 0
    print(access_count)
    print(page_faults)
    print(round(fault_rate, 3))
    print(len(frames))

simulate(1000)
results()