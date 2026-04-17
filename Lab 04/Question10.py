import random

PAGE_SIZE = 256
NUM_SEGMENTS = 6
PAGES_PER_SEGMENT = 8
FRAMES = 32

MEM_ACCESS_TIME = 100

segment_table = []
frame_table = [None] * FRAMES

tlb = []

tlb_hits = 0
tlb_misses = 0
page_faults = 0
access_count = 0
total_time = 0


def init():
    for i in range(NUM_SEGMENTS):
        segment_table.append({
            "base": i * PAGES_PER_SEGMENT,
            "limit": PAGES_PER_SEGMENT,
            "pages": [-1] * PAGES_PER_SEGMENT
        })


def search_tlb(seg, page):
    for s, p, f in tlb:
        if s == seg and p == page:
            return f
    return -1


def update_tlb(seg, page, frame):
    if len(tlb) >= 6:
        tlb.pop(0)
    tlb.append((seg, page, frame))


def alloc_frame(seg, page):
    global page_faults

    for i in range(FRAMES):
        if frame_table[i] is None:
            frame_table[i] = (seg, page)
            return i

    victim = random.randint(0, FRAMES - 1)
    frame_table[victim] = (seg, page)
    page_faults += 1
    return victim


def translate(addr):
    global tlb_hits, tlb_misses, access_count, total_time

    access_count += 1

    seg = addr // (PAGE_SIZE * PAGES_PER_SEGMENT)
    offset_within_seg = addr % (PAGE_SIZE * PAGES_PER_SEGMENT)
    page = offset_within_seg // PAGE_SIZE
    offset = offset_within_seg % PAGE_SIZE

    frame = search_tlb(seg, page)

    if frame != -1:
        tlb_hits += 1
        total_time += MEM_ACCESS_TIME + 10
    else:
        tlb_misses += 1

        frame = segment_table[seg]["pages"][page]

        if frame == -1:
            frame = alloc_frame(seg, page)
            segment_table[seg]["pages"][page] = frame

        update_tlb(seg, page, frame)
        total_time += 2 * MEM_ACCESS_TIME + 10

    physical_address = frame * PAGE_SIZE + offset
    return physical_address


def simulate(n):
    for _ in range(n):
        addr = random.randint(0, NUM_SEGMENTS * PAGES_PER_SEGMENT * PAGE_SIZE - 1)
        translate(addr)


def report():
    hit_ratio = tlb_hits / access_count if access_count else 0
    emat = total_time / access_count if access_count else 0

    print(access_count)
    print(page_faults)
    print(round(hit_ratio, 3))
    print(round(emat, 2))
    print(len(segment_table))


init()
simulate(1000)
report()