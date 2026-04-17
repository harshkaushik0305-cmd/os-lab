import random
from collections import defaultdict

FILE_SIZE = 200
BLOCK_SIZE = 1

def build_file():
    return list(range(FILE_SIZE))

def sequential_access(file_data, queries):
    steps = 0
    for q in queries:
        i = 0
        while i < len(file_data):
            steps += 1
            if file_data[i] == q:
                break
            i += 1
    return steps


def direct_access(file_data, queries):
    steps = 0
    for q in queries:
        steps += 1
        _ = file_data[q]
    return steps


def indexed_access(file_data, queries, index):
    steps = 0
    for q in queries:
        steps += 1
        block = index[q]
        steps += len(block)
        _ = block[0]
    return steps


def build_index(file_data):
    index = defaultdict(list)
    for i, v in enumerate(file_data):
        index[v // 10].append(v)
    return index


def generate_workload():
    return [random.randint(0, FILE_SIZE - 1) for _ in range(50)]


file_data = build_file()
queries = generate_workload()
index = build_index(file_data)

seq = sequential_access(file_data, queries)
direct = direct_access(file_data, queries)
indexed = indexed_access(file_data, queries, index)

print(queries[:10])
print(seq)
print(direct)
print(indexed)