import random

DISK_SIZE = 200
REQUESTS = 30


def fcfs(req, head):
    total = 0
    cur = head
    for r in req:
        total += abs(cur - r)
        cur = r
    return total


def sstf(req, head):
    reqs = req[:]
    cur = head
    total = 0

    while reqs:
        nxt = min(reqs, key=lambda x: abs(x - cur))
        total += abs(cur - nxt)
        cur = nxt
        reqs.remove(nxt)

    return total


def scan(req, head):
    reqs = sorted(req)
    cur = head
    total = 0

    left = [r for r in reqs if r < head]
    right = [r for r in reqs if r >= head]

    for r in right:
        total += abs(cur - r)
        cur = r

    total += abs(cur - DISK_SIZE)
    cur = DISK_SIZE

    for r in reversed(left):
        total += abs(cur - r)
        cur = r

    return total


def look(req, head):
    reqs = sorted(req)
    cur = head
    total = 0

    left = [r for r in reqs if r < head]
    right = [r for r in reqs if r >= head]

    for r in right:
        total += abs(cur - r)
        cur = r

    for r in reversed(left):
        total += abs(cur - r)
        cur = r

    return total


def run_workload(pattern):
    if pattern == "random":
        return [random.randint(0, DISK_SIZE) for _ in range(REQUESTS)]

    if pattern == "clustered":
        base = random.randint(20, 120)
        return [base + random.randint(-10, 10) for _ in range(REQUESTS)]

    return [random.randint(0, DISK_SIZE) for _ in range(REQUESTS)]


def evaluate(req):
    head = random.randint(0, DISK_SIZE)

    results = {
        "FCFS": fcfs(req, head),
        "SSTF": sstf(req, head),
        "SCAN": scan(req, head),
        "LOOK": look(req, head),
    }

    sorted_alg = sorted(results.items(), key=lambda x: x[1])

    return head, results, sorted_alg


for pattern in ["random", "clustered"]:
    req = run_workload(pattern)
    head, results, ranked = evaluate(req)

    print(pattern)
    print(req)
    print(head)
    print(results)
    print(ranked)