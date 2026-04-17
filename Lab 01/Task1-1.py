# Virtual memory (logical address space)
virtual_memory = list(range(16))  

# Physical memory (RAM frames)
num_frames = 4
physical_memory = [None] * num_frames

# Page table (page -> frame)
page_table = {}

# FIFO queue for replacement
frame_queue = []

# Page size
page_size = 4

# Counters
page_hits = 0
page_faults = 0


def load_page(page_number):
    global physical_memory, page_table, frame_queue

    # If there is free frame
    for i in range(num_frames):
        if physical_memory[i] is None:
            physical_memory[i] = page_number
            page_table[page_number] = i
            frame_queue.append(page_number)
            print(f"Loaded page {page_number} into frame {i}")
            return

    # If memory full → FIFO replacement
    old_page = frame_queue.pop(0)
    frame = page_table[old_page]

    print(f"Replacing page {old_page} from frame {frame}")

    del page_table[old_page]

    physical_memory[frame] = page_number
    page_table[page_number] = frame
    frame_queue.append(page_number)

    print(f"Loaded page {page_number} into frame {frame}")


def access_memory(virtual_address):
    global page_hits, page_faults

    page_number = virtual_address // page_size
    offset = virtual_address % page_size

    print(f"\nAccessing Virtual Address: {virtual_address}")

    if page_number in page_table:
        print("Page Hit")
        page_hits += 1
    else:
        print("Page Fault")
        page_faults += 1
        load_page(page_number)

    frame = page_table[page_number]

    physical_address = frame * page_size + offset

    print(f"Page Number: {page_number}")
    print(f"Frame Number: {frame}")
    print(f"Physical Address: {physical_address}")


# Test logical address accesses
addresses = [2, 3, 7, 2, 12, 8, 3]

for addr in addresses:
    access_memory(addr)

print("\nFinal Page Table:", page_table)
print("Physical Memory:", physical_memory)
print("Page Hits:", page_hits)
print("Page Faults:", page_faults)