import random

DISK_SIZE = 200
TRACK_TIME = 0.5
ROTATIONAL_LATENCY = 2.0
TRANSFER_TIME = 0.2

def seek_time(current, target):
    return abs(current - target) * TRACK_TIME

def access_time(current, target):
    return seek_time(current, target) + ROTATIONAL_LATENCY + TRANSFER_TIME

def fcfs(requests, head):
    total = 0
    curr = head

    for r in requests:
        total += access_time(curr, r)
        curr = r

    return total


def sstf(requests, head):
    reqs = requests[:]
    curr = head
    total = 0

    while reqs:
        nxt = min(reqs, key=lambda x: abs(x - curr))
        total += access_time(curr, nxt)
        curr = nxt
        reqs.remove(nxt)

    return total


def scan(requests, head):
    left = sorted([r for r in requests if r < head])
    right = sorted([r for r in requests if r >= head])

    curr = head
    total = 0

    for r in right:
        total += access_time(curr, r)
        curr = r

    for r in reversed(left):
        total += access_time(curr, r)
        curr = r

    return total


requests = [random.randint(0, DISK_SIZE) for _ in range(15)]
head = random.randint(0, DISK_SIZE)

print(requests)
print(head)
print(fcfs(requests, head))
print(sstf(requests, head))
print(scan(requests, head))