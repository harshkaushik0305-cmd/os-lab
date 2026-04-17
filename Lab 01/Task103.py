# TLB Simulation

from collections import deque

# Page table (page -> frame mapping)
page_table = {
    0: 5,
    1: 2,
    2: 1,
    3: 7,
    4: 3,
    5: 6
}

# TLB size
TLB_SIZE = 3

# TLB cache (page -> frame)
tlb = {}

# FIFO queue for TLB replacement
tlb_queue = deque()

# Page size
PAGE_SIZE = 4

# Logical address sequence
logical_addresses = [0, 1, 5, 8, 9, 12, 1, 0, 20, 21, 5]

# Statistics
tlb_hits = 0
tlb_misses = 0

# Access time assumptions
TLB_ACCESS_TIME = 1
MEMORY_ACCESS_TIME = 5

time_with_tlb = 0
time_without_tlb = 0


def access_memory(logical_address):
    global tlb_hits, tlb_misses, time_with_tlb, time_without_tlb

    page = logical_address // PAGE_SIZE
    offset = logical_address % PAGE_SIZE

    # Without TLB
    frame = page_table.get(page, -1)
    physical_address = frame * PAGE_SIZE + offset
    time_without_tlb += MEMORY_ACCESS_TIME * 2

    # With TLB
    if page in tlb:
        tlb_hits += 1
        frame = tlb[page]
        time_with_tlb += TLB_ACCESS_TIME + MEMORY_ACCESS_TIME
    else:
        tlb_misses += 1
        frame = page_table.get(page, -1)
        time_with_tlb += TLB_ACCESS_TIME + MEMORY_ACCESS_TIME * 2

        # Add entry to TLB
        if len(tlb) >= TLB_SIZE:
            old_page = tlb_queue.popleft()
            del tlb[old_page]

        tlb[page] = frame
        tlb_queue.append(page)

    physical_address = frame * PAGE_SIZE + offset

    print(f"Logical Address: {logical_address} -> Physical Address: {physical_address}")


# Simulate memory accesses
for addr in logical_addresses:
    access_memory(addr)


# Calculate hit ratio
total_accesses = len(logical_addresses)
hit_ratio = tlb_hits / total_accesses

print("\n--- TLB Statistics ---")
print("Total Accesses:", total_accesses)
print("TLB Hits:", tlb_hits)
print("TLB Misses:", tlb_misses)
print("TLB Hit Ratio:", round(hit_ratio, 3))

print("\n--- Performance Comparison ---")
print("Time without TLB:", time_without_tlb)
print("Time with TLB:", time_with_tlb)
print("Time Saved:", time_without_tlb - time_with_tlb)