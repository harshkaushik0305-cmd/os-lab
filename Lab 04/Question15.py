import random

DISK_SIZE = 200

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


requests = [random.randint(0, DISK_SIZE) for _ in range(15)]
head = random.randint(0, DISK_SIZE)

print(requests)
print(head)
print(fcfs(requests, head))
print(sstf(requests, head))
print(scan(requests, head))
print(look(requests, head))