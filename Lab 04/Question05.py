import random

PAGE_SIZE = 256
VIRTUAL_ADDRESS_SPACE = 65536
NUM_PAGES = VIRTUAL_ADDRESS_SPACE // PAGE_SIZE
FRAMES = 128

LEVEL1_SIZE = 16
LEVEL2_SIZE = NUM_PAGES // LEVEL1_SIZE

MEM_ACCESS_TIME = 100

page_table_flat = [-1] * NUM_PAGES

level1 = [None] * LEVEL1_SIZE

frames = [None] * FRAMES

flat_access_time = 0
hier_access_time = 0
flat_accesses = 0
hier_accesses = 0

def get_page_offset(addr):
    return addr // PAGE_SIZE, addr % PAGE_SIZE

def alloc_frame(page):
    for i in range(FRAMES):
        if frames[i] is None:
            frames[i] = page
            return i
    victim = random.randint(0, FRAMES - 1)
    frames[victim] = page
    return victim

def translate_flat(addr):
    global flat_access_time, flat_accesses
    flat_accesses += 1
    page, offset = get_page_offset(addr)
    frame = page_table_flat[page]
    if frame == -1:
        frame = alloc_frame(page)
        page_table_flat[page] = frame
    flat_access_time += 2 * MEM_ACCESS_TIME
    return frame * PAGE_SIZE + offset

def translate_hier(addr):
    global hier_access_time, hier_accesses
    hier_accesses += 1
    page, offset = get_page_offset(addr)
    l1_index = page // LEVEL2_SIZE
    l2_index = page % LEVEL2_SIZE

    if level1[l1_index] is None:
        level1[l1_index] = [-1] * LEVEL2_SIZE

    l2 = level1[l1_index]
    frame = l2[l2_index]

    if frame == -1:
        frame = alloc_frame(page)
        l2[l2_index] = frame

    hier_access_time += 3 * MEM_ACCESS_TIME
    return frame * PAGE_SIZE + offset

def simulate(n):
    for _ in range(n):
        addr = random.randint(0, VIRTUAL_ADDRESS_SPACE - 1)
        translate_flat(addr)
        translate_hier(addr)

def memory_usage_flat():
    return NUM_PAGES * 4

def memory_usage_hier():
    total = LEVEL1_SIZE * 4
    for entry in level1:
        if entry is not None:
            total += LEVEL2_SIZE * 4
    return total

simulate(1000)

print("FLAT")
print(flat_accesses)
print(flat_access_time / flat_accesses)
print(memory_usage_flat())

print("HIERARCHICAL")
print(hier_accesses)
print(hier_access_time / hier_accesses)
print(memory_usage_hier())