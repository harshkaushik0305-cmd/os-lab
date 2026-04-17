import random

READ = 1
WRITE = 2
EXEC = 4

segments = {
    0: {"base": 0, "limit": 100, "perm": READ | EXEC, "owner": "A"},
    1: {"base": 100, "limit": 200, "perm": READ | WRITE, "owner": "A"},
    2: {"base": 200, "limit": 150, "perm": READ, "owner": "B"},
    3: {"base": 350, "limit": 120, "perm": READ | WRITE, "owner": "shared"},
}

sharing_map = {
    "A": [0, 1, 3],
    "B": [2, 3],
    "C": [3]
}

fault_log = []
access_count = 0
fault_count = 0


def check_permission(segment_id, mode):
    perm = segments[segment_id]["perm"]
    return (perm & mode) == mode


def translate(segment_id, offset, mode, process):
    global access_count, fault_count

    access_count += 1

    if segment_id not in segments:
        fault_count += 1
        fault_log.append(f"Invalid segment {segment_id} by {process}")
        return None

    seg = segments[segment_id]

    if offset < 0 or offset >= seg["limit"]:
        fault_count += 1
        fault_log.append(f"Segmentation fault: PID={process}, seg={segment_id}, offset={offset}")
        return None

    if process not in sharing_map or segment_id not in sharing_map[process]:
        fault_count += 1
        fault_log.append(f"Access denied: PID={process}, seg={segment_id}")
        return None

    if not check_permission(segment_id, mode):
        fault_count += 1
        fault_log.append(f"Protection fault: PID={process}, seg={segment_id}, mode={mode}")
        return None

    physical_address = segments[segment_id]["base"] + offset
    return physical_address


def simulate(n):
    processes = ["A", "B", "C"]
    modes = [READ, WRITE, EXEC]

    for _ in range(n):
        pid = random.choice(processes)
        seg = random.randint(0, 3)
        off = random.randint(0, 250)
        mode = random.choice(modes)
        translate(seg, off, mode, pid)


def report():
    print(access_count)
    print(fault_count)
    print(round(fault_count / access_count, 3))
    print(len(fault_log))
    print(fault_log[:5])


simulate(1000)
report()