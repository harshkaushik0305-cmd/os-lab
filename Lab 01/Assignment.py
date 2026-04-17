import collections
import tkinter as tk
from tkinter import messagebox
import random

class AdvancedMMU:
    def __init__(self):
        self.PAGE_SIZE = 4096
        self.OFFSET_BITS = 12
        self.tlb = collections.OrderedDict()  # LRU TLB
        self.tlb_size = 4
        self.page_directory = {} # Level 1 Table
        # Segmentation Table: {Name: (Base, Limit)}
        self.segments = {
            "CODE": (0x0000, 0x4000), 
            "DATA": (0x4000, 0x8000),
            "STACK": (0x8000, 0x2000)
        }
        self.page_faults = 0

    def translate(self, logical_addr, segment_name, prefetch=False):
        # 1. Segmentation Check (Assignment 4)
        base, limit = self.segments.get(segment_name, (0, 0))
        if logical_addr < 0 or logical_addr >= limit:
            return None, "SEGFAULT"

        # Calculate Virtual Page Number (VPN)
        vpn = (base + logical_addr) >> self.OFFSET_BITS
        offset = (base + logical_addr) & (self.PAGE_SIZE - 1)

        # 2. TLB Lookup (Assignment 7)
        if vpn in self.tlb:
            self.tlb.move_to_end(vpn)
            phys_addr = (self.tlb[vpn] << self.OFFSET_BITS) | offset
            return phys_addr, "TLB HIT"

        # 3. Multi-level Page Table Walk (Assignment 1)
        pde_idx = (vpn >> 10) & 0x3FF # Page Directory Index
        pte_idx = vpn & 0x3FF         # Page Table Index
        
        if pde_idx not in self.page_directory:
            self.page_directory[pde_idx] = {} # Demand Paging (Assignment 2)
            self.page_faults += 1
        
        if pte_idx not in self.page_directory[pde_idx]:
            # Simulate mapping to a physical frame
            self.page_directory[pde_idx][pte_idx] = vpn + 500 
            if not prefetch: self.page_faults += 1
            
            # Simple Prefetching Logic (Assignment 2)
            if prefetch:
                self.translate(logical_addr + self.PAGE_SIZE, segment_name, prefetch=False)

        frame = self.page_directory[pde_idx][pte_idx]
        
        # Update TLB
        self.tlb[vpn] = frame
        if len(self.tlb) > self.tlb_size:
            self.tlb.popitem(last=False)
            
        return (frame << self.OFFSET_BITS) | offset, "PAGE TABLE WALK"


def simulate_replacement(pages, capacity, algo="FIFO"):
    faults = 0
    memory = [] # For FIFO/LRU
    
    if algo == "FIFO":
        for p in pages:
            if p not in memory:
                if len(memory) >= capacity: memory.pop(0)
                memory.append(p)
                faults += 1
    elif algo == "LRU":
        for p in pages:
            if p not in memory:
                if len(memory) >= capacity: memory.pop(0)
                memory.append(p)
                faults += 1
            else:
                memory.append(memory.pop(memory.index(p)))
    elif algo == "CLOCK":
        frames = [-1] * capacity
        use_bits = [0] * capacity
        ptr = 0
        for p in pages:
            if p in frames:
                use_bits[frames.index(p)] = 1
            else:
                while use_bits[ptr] == 1:
                    use_bits[ptr] = 0
                    ptr = (ptr + 1) % capacity
                frames[ptr] = p
                use_bits[ptr] = 1
                ptr = (ptr + 1) % capacity
                faults += 1
    return faults

class ReplacementGui:
    def __init__(self, root):
        self.root = root
        self.root.title("OS Memory Simulator 2026")
        
        tk.Label(root, text="Page Reference String (e.g. 1,2,3,4,1,2,5):").pack(pady=5)
        self.entry_seq = tk.Entry(root, width=50)
        self.entry_seq.insert(0, "7,0,1,2,0,3,0,4,2,3,0,3,2")
        self.entry_seq.pack()

        self.canvas = tk.Canvas(root, width=800, height=300, bg="#f0f0f0")
        self.canvas.pack(pady=10)

        btn_frame = tk.Frame(root)
        btn_frame.pack()
        
        tk.Button(btn_frame, text="Run FIFO", command=lambda: self.visualize("FIFO")).pack(side="left", padx=5)
        tk.Button(btn_frame, text="Run LRU", command=lambda: self.visualize("LRU")).pack(side="left", padx=5)
        tk.Button(btn_frame, text="Run CLOCK", command=lambda: self.visualize("CLOCK")).pack(side="left", padx=5)

    def visualize(self, algo):
        self.canvas.delete("all")
        pages = [x.strip() for x in self.entry_seq.get().split(",")]
        capacity = 3
        frames = []
        x_start = 30
        faults = 0

        for idx, p in enumerate(pages):
            hit = False
            if p in frames:
                hit = True
                if algo == "LRU":
                    frames.append(frames.pop(frames.index(p)))
            else:
                faults += 1
                if len(frames) >= capacity:
                    frames.pop(0)
                frames.append(p)

            # Draw
            color = "#90ee90" if hit else "#ffcccb"
            self.canvas.create_text(x_start + (idx*40), 30, text=p, font=("Arial", 10, "bold"))
            for i in range(capacity):
                val = frames[i] if i < len(frames) else "-"
                self.canvas.create_rectangle(x_start + (idx*40) - 15, 50 + (i*30), 
                                            x_start + (idx*40) + 15, 80 + (i*30), fill=color)
                self.canvas.create_text(x_start + (idx*40), 65 + (i*30), text=val)
        
        self.canvas.create_text(400, 250, text=f"Algorithm: {algo} | Total Page Faults: {faults}", 
                                font=("Arial", 12, "bold"), fill="blue")


if __name__ == "__main__":
    # Part 1: Demonstrate MMU Translation
    print("--- 1. Multi-Level Paging + Segmentation + TLB ---")
    mmu = AdvancedMMU()
    addr, msg = mmu.translate(0x100, "CODE", prefetch=True)
    print(f"Logical 0x100 (CODE) -> Physical {hex(addr) if addr else 'N/A'} [{msg}]")
    
    # Part 2: Compare Algorithms (Assignment 3 & 5)
    print("\n--- 3 & 5. Algorithm Comparison ---")
    workload = [random.randint(0, 7) for _ in range(20)]
    print(f"Workload: {workload}")
    for a in ["FIFO", "LRU", "CLOCK"]:
        f = simulate_replacement(workload, 3, a)
        print(f"{a} Page Faults: {f}")

    # Part 3: Launch GUI (Assignment 8)
    root = tk.Tk()
    app = ReplacementGui(root)
    root.mainloop()