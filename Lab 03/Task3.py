def lru_stack(pages, capacity):
    stack = []
    faults = 0

    for page in pages:
        if page in stack:
            stack.remove(page)
        else:
            faults += 1
            if len(stack) == capacity:
                stack.pop(0)
        stack.append(page)

    return faults