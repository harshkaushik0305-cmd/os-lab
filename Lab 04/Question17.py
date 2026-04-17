import random
import time
from collections import deque

BUFFER_SIZE = 5
INTERRUPT_LATENCY = 2
SERVICE_TIME = 3

buffer = deque(maxlen=BUFFER_SIZE)
interrupt_queue = deque()

completed = []
waiting_time = []

current_time = 0


def generate_io_requests(n):
    reqs = []
    t = 0
    for i in range(n):
        t += random.randint(1, 4)
        reqs.append({"id": i, "arrival": t, "service": random.randint(2, 6)})
    return reqs


def device_handler(req):
    global current_time

    start_wait = max(current_time, req["arrival"])
    wait = start_wait - req["arrival"]
    waiting_time.append(wait)

    current_time = start_wait + req["service"]
    completed.append(req["id"])


def interrupt_handler():
    global current_time

    while interrupt_queue:
        req = interrupt_queue.popleft()
        current_time += INTERRUPT_LATENCY
        device_handler(req)


def simulate(reqs):
    global buffer

    i = 0
    n = len(reqs)

    while i < n or buffer:

        while i < n and len(buffer) < BUFFER_SIZE and reqs[i]["arrival"] <= current_time:
            buffer.append(reqs[i])
            i += 1

        if buffer:
            req = buffer.popleft()
            interrupt_queue.append(req)
            interrupt_handler()
        else:
            if i < n:
                current_time = reqs[i]["arrival"]


def report():
    avg_wait = sum(waiting_time) / len(waiting_time) if waiting_time else 0
    print(len(completed))
    print(round(avg_wait, 3))
    print(current_time)


reqs = generate_io_requests(20)
simulate(reqs)
report()