import random

PAGE_SIZE = 256
NUM_PAGES = 64
NUM_FRAMES = 16
TLB_SIZE = 8
MEM_ACCESS_TIME = 100
TLB_ACCESS_TIME = 10

page_table = [-1] * NUM_PAGES
frame_usage = [None] * NUM_FRAMES
tlb = []

tlb_hits = 0
tlb_misses = 0
page_faults = 0
access_count = 0

def get_page_offset(logical_address):
    return logical_address // PAGE_SIZE, logical_address % PAGE_SIZE

def search_tlb(page):
    for p, f in tlb:
        if p == page:
            return f
    return -1

def update_tlb(page, frame):
    if len(tlb) >= TLB_SIZE:
        tlb.pop(0)
    tlb.append((page, frame))

def allocate_frame(page):
    global page_faults
    for i in range(NUM_FRAMES):
        if frame_usage[i] is None:
            frame_usage[i] = page
            page_table[page] = i
            return i
    page_faults += 1
    victim = random.randint(0, NUM_FRAMES - 1)
    old_page = frame_usage[victim]
    page_table[old_page] = -1
    frame_usage[victim] = page
    page_table[page] = victim
    return victim

def translate(logical_address):
    global tlb_hits, tlb_misses, access_count
    access_count += 1
    page, offset = get_page_offset(logical_address)
    frame = search_tlb(page)
    if frame != -1:
        tlb_hits += 1
        access_time = TLB_ACCESS_TIME + MEM_ACCESS_TIME
    else:
        tlb_misses += 1
        frame = page_table[page]
        if frame == -1:
            frame = allocate_frame(page)
        update_tlb(page, frame)
        access_time = TLB_ACCESS_TIME + 2 * MEM_ACCESS_TIME
    physical_address = frame * PAGE_SIZE + offset
    return physical_address, access_time

def simulate(n):
    total_time = 0
    for _ in range(n):
        la = random.randint(0, PAGE_SIZE * NUM_PAGES - 1)
        _, t = translate(la)
        total_time += t
    return total_time

def show(total_time):
    hit_ratio = tlb_hits / access_count if access_count else 0
    emat = total_time / access_count if access_count else 0
    page_table_size = NUM_PAGES * 4
    print(access_count)
    print(tlb_hits)
    print(tlb_misses)
    print(round(hit_ratio, 3))
    print(page_faults)
    print(round(emat, 2))
    print(page_table_size)

total_time = simulate(1000)
show(total_time)

