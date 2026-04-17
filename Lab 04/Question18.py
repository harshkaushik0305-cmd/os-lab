import random

DISK_SIZE = 200


def contiguous_allocate(files):
    disk = [None] * DISK_SIZE
    allocations = {}
    failures = 0

    for fid, size in files:
        found = False

        for i in range(DISK_SIZE - size):
            if all(disk[j] is None for j in range(i, i + size)):
                for j in range(i, i + size):
                    disk[j] = fid
                allocations[fid] = list(range(i, i + size))
                found = True
                break

        if not found:
            failures += 1

    return allocations, failures


def linked_allocate(files):
    free_list = list(range(DISK_SIZE))
    allocations = {}
    failures = 0

    for fid, size in files:
        if len(free_list) < size:
            failures += 1
            continue

        blocks = random.sample(free_list, size)
        for b in blocks:
            free_list.remove(b)
        allocations[fid] = blocks

    return allocations, failures


def indexed_allocate(files):
    free_list = list(range(DISK_SIZE))
    allocations = {}
    index_table = {}
    failures = 0

    for fid, size in files:
        if len(free_list) < size + 1:
            failures += 1
            continue

        index_block = free_list.pop(0)
        data_blocks = free_list[:size]
        free_list = free_list[size:]

        index_table[fid] = index_block
        allocations[fid] = data_blocks

    return allocations, index_table, failures


def generate_files(n):
    return [(i, random.randint(5, 20)) for i in range(n)]


files = generate_files(15)

c_alloc, c_fail = contiguous_allocate(files)
l_alloc, l_fail = linked_allocate(files)
i_alloc, index_tbl, i_fail = indexed_allocate(files)

print(files)
print(c_fail)
print(l_fail)
print(i_fail)
print(len(c_alloc), len(l_alloc), len(i_alloc))