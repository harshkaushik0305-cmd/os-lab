# Page Tables: {process: {virtual_page: frame}}
PT = {
    "P1": {0: 1, 1: 2},
    "P2": {0: 3, 1: 4}
}

# Physical Memory: {frame: [data list]}
MEM = {
    1: [10, 11, 12],
    2: [20, 21, 22],
    3: [30, 31, 32],
    4: [40, 41, 42]
}

# Currently running process
RUN = None

def context_switch(process):
    global RUN
    RUN = process
    print(f"\n[Context Switch] Now running: {RUN}")


def translate(process, virtual_page, offset):
    if process not in PT:
        raise Exception("Invalid process")

    if virtual_page not in PT[process]:
        raise Exception("Invalid virtual page")

    frame = PT[process][virtual_page]
    return frame, offset


def read(process, virtual_page, offset):
    frame, offset = translate(process, virtual_page, offset)

    value = MEM[frame][offset]
    print(f"[READ] {process}: (v={virtual_page}, d={offset}) "
          f"-> (f={frame}, d={offset}) = {value}")
    return value


def write(process, virtual_page, offset, value):
    frame, offset = translate(process, virtual_page, offset)

    MEM[frame][offset] = value
    print(f"[WRITE] {process}: (v={virtual_page}, d={offset}) "
          f"-> (f={frame}, d={offset}) = {value}")

def simulate():
    # Step 1: Run P1
    context_switch("P1")
    read("P1", 0, 1)       # Should access frame 1
    write("P1", 1, 2, 99)  # Modify frame 2

    # Step 2: Switch to P2
    context_switch("P2")
    read("P2", 0, 0)       # Should access frame 3
    write("P2", 1, 1, 77)  # Modify frame 4

    # Step 3: Back to P1
    context_switch("P1")
    read("P1", 1, 2)       # Should see 99 (its own write)

    # Step 4: Back to P2
    context_switch("P2")
    read("P2", 1, 1)       # Should see 77 (its own write)


if __name__ == "__main__":
    simulate()