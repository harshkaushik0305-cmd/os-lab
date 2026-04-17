import math

# --- Simulation Constants ---
PHYSICAL_MEM_SIZE = 4096  # RAM
PAGE_SIZE = 64            # Size of a single page/frame
MEM_MAP = [None] * PHYSICAL_MEM_SIZE # Simulated Physical Memory space

def translate_address(logical_addr, mode, config):
    if mode == "base-limit":
        # config = {'base': int, 'limit': int}
        base, limit = config['base'], config['limit']
        if logical_addr >= limit:
            return "SEGFAULT: Address beyond limit"
        return base + logical_addr

    elif mode == "paging":
        # config = {'page_table': {page_num: frame_num}}
        page_num = logical_addr // PAGE_SIZE
        offset = logical_addr % PAGE_SIZE
        
        if page_num not in config['page_table']:
            return "PAGE FAULT: Page not in memory"
        
        frame_num = config['page_table'][page_num]
        return (frame_num * PAGE_SIZE) + offset

    elif mode == "segmentation":
        seg_id = logical_addr >> 8  
        offset = logical_addr & 0xFF
        
        if seg_id not in config['seg_table']:
            return "SEGFAULT: Invalid Segment ID"
        
        base, limit = config['seg_table'][seg_id]
        if offset >= limit:
            return "SEGFAULT: Offset exceeds segment limit"
        
        return base + offset

def mmu_controller(process_size, access_pattern, logical_addr):
    print(f"\n--- Requesting Address {logical_addr} (Process Size: {process_size}B) ---")
    
    # 1. Decision Engine
    if process_size < 128:
        mode = "base-limit"
        config = {'base': 512, 'limit': 128}
    elif access_pattern == "modular":
        mode = "segmentation"
        config = {'seg_table': {0: (1024, 100), 1: (2048, 250)}} # 0: Code, 1: Data
    else:
        mode = "paging"
        config = {'page_table': {0: 5, 1: 12, 2: 8}} # Page 0 -> Frame 5, etc.

    # 2. Execution
    physical_addr = translate_address(logical_addr, mode, config)
    
    print(f"Selected Mode: {mode.upper()}")
    print(f"Physical Destination: {physical_addr}")
    return physical_addr

# Case A: Small process (Base-Limit)
mmu_controller(64, "linear", 20)

# Case B: Large fragmented process (Paging)
mmu_controller(1024, "random", 70) # Page 1, Offset 6 (1*64 + 6) -> Frame 12

# Case C: Modular process (Segmentation)
# Address 260: binary 100000100 -> Seg ID 1 (bit 9), Offset 4
mmu_controller(512, "modular", 260)