import random

PAGE_SIZE = 256
NUM_PAGES = 64
NUM_FRAMES = 8

MEM_ACCESS_TIME = 100
PAGE_FAULT_SERVICE_TIME = 10000

page_table = [-1] * NUM_PAGES
frames = [None] * NUM_FRAMES

access_count = 0
page_faults = 0
total_time = 0

def get_page(addr):
    return addr // PAGE_SIZE

def allocate(page):
    global page_faults
    page_faults += 1
    for i in range(NUM_FRAMES):
        if frames[i] is None:
            frames[i] = page
            page_table[page] = i
            return i
    victim = random.randint(0, NUM_FRAMES - 1)
    old = frames[victim]
    page_table[old] = -1
    frames[victim] = page
    page_table[page] = victim
    return victim

def access(addr):
    global access_count, total_time
    access_count += 1
    page = get_page(addr)
    frame = page_table[page]
    if frame == -1:
        allocate(page)
        total_time += PAGE_FAULT_SERVICE_TIME + MEM_ACCESS_TIME
    else:
        total_time += MEM_ACCESS_TIME

def simulate(n):
    for _ in range(n):
        if random.random() < 0.7:
            base = random.randint(0, NUM_PAGES - 1)
            addr = base * PAGE_SIZE + random.randint(0, PAGE_SIZE - 1)
        else:
            addr = random.randint(0, NUM_PAGES * PAGE_SIZE - 1)
        access(addr)

def results():
    fault_rate = page_faults / access_count if access_count else 0
    emat = total_time / access_count if access_count else 0
    print(access_count)
    print(page_faults)
    print(round(fault_rate, 3))
    print(round(emat, 2))

simulate(1000)
results()