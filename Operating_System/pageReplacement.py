def fifo_page_replacement(pages, frames):
    memory = []
    page_faults = 0
    print("\nFIFO Page Replacement Simulation:")
    for page in pages:
        if page not in memory:
            page_faults += 1
            if len(memory) < frames:
                memory.append(page)
            else:
                memory.pop(0)  # Remove oldest
                memory.append(page)
            status = "Page Fault"
        else:
            status = "Hit"
        print(f"Page: {page} | Frames: {memory} | {status}")
    print(f"\nTotal Page Faults (FIFO): {page_faults}\n")
    return page_faults

def lru_page_replacement(pages, frame_count):
    memory = []
    recent = {}

    for i, page in enumerate(pages):
        if page in memory:
            print(f"Page: {page} | Frames: {memory} | Hit")
        else:
            if len(memory) < frame_count:
                memory.append(page)
                print(f"Page: {page} | Frames: {memory} | Page Fault")
            else:
                # Find least recently used page
                lru_page = min(recent, key=recent.get)
                if lru_page in memory:
                    memory.remove(lru_page)
                memory.append(page)
                print(f"Page: {page} | Frames: {memory} | Page Fault")
        # Update usage time
        recent[page] = i



def optimal_page_replacement(pages, frames):
    memory = []
    page_faults = 0
    print("\nOptimal Page Replacement Simulation:")
    for i in range(len(pages)):
        page = pages[i]
        if page not in memory:
            page_faults += 1
            if len(memory) < frames:
                memory.append(page)
            else:
                # Predict future use
                future_use = {}
                for p in memory:
                    if p in pages[i+1:]:
                        future_use[p] = pages[i+1:].index(p)
                    else:
                        future_use[p] = float('inf')
                # Replace the page used farthest in the future
                page_to_remove = max(future_use, key=future_use.get)
                memory.remove(page_to_remove)
                memory.append(page)
            status = "Page Fault"
        else:
            status = "Hit"
        print(f"Page: {page} | Frames: {memory} | {status}")
    print(f"\nTotal Page Faults (Optimal): {page_faults}\n")
    return page_faults


# ------------------ MAIN ------------------
if __name__ == "__main__":
    print("=== Page Replacement Algorithm Simulation ===")
    ref_str = input("Enter reference string (space-separated): ")
    pages = list(map(int, ref_str.split()))
    frames = int(input("Enter number of frames: "))

    fifo_page_replacement(pages, frames)
    lru_page_replacement(pages, frames)
    optimal_page_replacement(pages, frames)
