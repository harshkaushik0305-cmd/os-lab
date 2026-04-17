import random
from collections import deque, defaultdict

# -------------------------------
# 🔹 Real-Time Task Generator
# -------------------------------
class Task:
    def __init__(self, id, pages, execution_time, deadline):
        self.id = id
        self.pages = pages
        self.execution_time = execution_time  # base execution time
        self.deadline = deadline
        self.start_time = None
        self.finish_time = None

def generate_tasks(num_tasks=50, max_pages=50):
    tasks = []
    for i in range(num_tasks):
        pages = [random.randint(0, max_pages) for _ in range(10)]
        exec_time = random.randint(5, 15)
        deadline = exec_time + random.randint(0, 10)  # soft deadlines
        tasks.append(Task(i, pages, exec_time, deadline))
    return tasks

# -------------------------------
# 🔹 Page Replacement Policies
# -------------------------------
def fifo(task_pages, capacity):
    q = deque()
    faults = 0
    for p in task_pages:
        if p not in q:
            faults += 1
            if len(q) == capacity:
                q.popleft()
            q.append(p)
    return faults

def lru(task_pages, capacity):
    frame = []
    faults = 0
    for p in task_pages:
        if p not in frame:
            faults += 1
            if len(frame) == capacity:
                frame.pop(0)
        else:
            frame.remove(p)
        frame.append(p)
    return faults

def lfu(task_pages, capacity):
    frame = []
    freq = defaultdict(int)
    faults = 0
    for p in task_pages:
        freq[p] += 1
        if p not in frame:
            faults += 1
            if len(frame) == capacity:
                victim = min(frame, key=lambda x: freq[x])
                frame.remove(victim)
            frame.append(p)
    return faults

# -------------------------------
# 🔹 Simulation Function
# -------------------------------
def simulate_rtos(tasks, capacity, policy):
    deadline_misses = 0
    latencies = []

    policy_func = {"FIFO": fifo, "LRU": lru, "LFU": lfu}[policy]

    for task in tasks:
        faults = policy_func(task.pages, capacity)
        # Assume each page fault adds 1 time unit
        actual_execution = task.execution_time + faults
        latencies.append(actual_execution)
        if actual_execution > task.deadline:
            deadline_misses += 1

    avg_latency = sum(latencies) / len(latencies)
    latency_variation = max(latencies) - min(latencies)

    return {
        "deadline_misses": deadline_misses,
        "avg_latency": avg_latency,
        "latency_variation": latency_variation
    }

# -------------------------------
# 🔹 Run Simulation
# -------------------------------
tasks = generate_tasks()
capacity = 10
policies = ["FIFO", "LRU", "LFU"]

results = {}
for p in policies:
    results[p] = simulate_rtos(tasks, capacity, p)

# Print results
for policy, metrics in results.items():
    print(f"\nPolicy: {policy}")
    for k, v in metrics.items():
        print(f"{k}: {v:.2f}")