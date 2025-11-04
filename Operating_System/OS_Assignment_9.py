class Process:
    def __init__(self, pid, at, bt, pr): 
        self.pid = pid        # Process ID
        self.at = at          # Arrival Time
        self.bt = bt          # Burst Time
        self.pr = pr          # Priority
        self.rt = bt          # Remaining Time
        self.ct = 0           # Completion Time
        self.tat = 0          # Turnaround Time
        self.wt = 0           # Waiting Time
        self.rtime = -1       # Response Time (first run - arrival)

def calc_metrics(processes):
    for p in processes:
        p.tat = p.ct - p.at
        p.wt = p.tat - p.bt
        p.rtime = p.rtime - p.at if p.rtime != -1 else 0
    avg_tat = sum(p.tat for p in processes) / len(processes)
    avg_wt = sum(p.wt for p in processes) / len(processes)
    avg_rt = sum(p.rtime for p in processes) / len(processes)
    return avg_tat, avg_wt, avg_rt
  
# 1. First Come First Serve (Non-Preemptive)
def fcfs(processes):
    time = 0
    gantt = []
    processes.sort(key=lambda x: x.at)
    for p in processes:
        if time < p.at:   # CPU idle until process arrives
            time = p.at
        p.rtime = time
        gantt.extend([p.pid] * p.bt)
        time += p.bt
        p.ct = time
    return gantt

# 2. Preemptive Priority / 3. Preemptive SJF (SRTF)
def preemptive(processes, mode="priority"):
    time = 0
    completed = 0
    gantt = []
    n = len(processes)
    processes.sort(key=lambda x: x.at)
    current_process = None

    while completed < n:
        # Get all newly arrived processes at current time
        new_arrivals = [p for p in processes if p.at == time and p.rt > 0]
        
        # Rebuild ready queue every time unit with all eligible processes
        ready = []
        for p in processes:
            if p.at <= time and p.rt > 0:
                ready.append(p)

        if not ready:
            time += 1
            current_process = None
            continue

        # Sort based on scheduling criteria
        if mode == "priority":
            ready.sort(key=lambda x: (x.pr, x.at))
        else:  # SRTF
            # For SRTF: sort by remaining time, then prefer newly arrived processes
            ready.sort(key=lambda x: (x.rt, x not in new_arrivals, x.at))

        current = ready[0]
        
        # Mark response time on first execution
        if current.rtime == -1:
            current.rtime = time
        
        # Only add to gantt chart if process changes
        if current != current_process:
            current_process = current
            
        gantt.append(current.pid)
        current.rt -= 1
        time += 1

        if current.rt == 0:
            current.ct = time
            completed += 1
            current_process = None
            
    return gantt

# 4. Non-Preemptive Priority / 5. Non-Preemptive SJF
def non_preemptive(processes, mode="priority"):
    time = 0
    gantt = []
    completed = 0
    n = len(processes)
    processes.sort(key=lambda x: x.at)

    while completed < n:
        ready = [p for p in processes if p.at <= time and p.ct == 0]
        if not ready:
            time += 1
            continue
        if mode == "priority":
            ready.sort(key=lambda x: (x.pr, x.at))
        else:  # SJF
            ready.sort(key=lambda x: (x.bt, x.at))

        current = ready[0]
        current.rtime = time
        gantt.extend([current.pid] * current.bt)
        time += current.bt
        current.ct = time
        completed += 1
    return gantt

# 6. Round Robin
def round_robin(processes, quantum):
    time = 0
    gantt = []
    queue = []
    processes.sort(key=lambda x: x.at)
    n = len(processes)
    completed = 0
    added = [False] * n  # Track which processes have been added

    while completed < n:
        # Add newly arrived processes to queue
        for i, p in enumerate(processes):
            if p.at <= time and not added[i] and p.rt > 0:
                queue.append(p)
                added[i] = True

        if not queue:
            time += 1
            continue

        current = queue.pop(0)
        if current.rtime == -1:
            current.rtime = time
        run_time = min(quantum, current.rt)
        gantt.extend([current.pid] * run_time)
        time += run_time
        current.rt -= run_time

        # Add newly arrived processes during execution
        for i, p in enumerate(processes):
            if p.at <= time and not added[i] and p.rt > 0:
                queue.append(p)
                added[i] = True

        if current.rt > 0:
            queue.append(current)
        else:
            current.ct = time
            completed += 1
            
    return gantt


if __name__ == "__main__":
    print("Choose Scheduling Algorithm:")
    print("1. FCFS (Non-Preemptive)")
    print("2. Preemptive Priority")
    print("3. Preemptive SJF (SRTF)")
    print("4. Non-Preemptive Priority")
    print("5. Non-Preemptive SJF")
    print("6. Round Robin")
    choice = int(input("Enter choice: "))
    
    n = int(input("\nEnter number of processes: "))
    processes = []
    
    # Check if priority is needed for the chosen algorithm
    priority_needed = choice in [2, 4]
    
    for i in range(n):
        at = int(input(f"Arrival time of P{i+1}: "))
        bt = int(input(f"Burst time of P{i+1}: "))
        if priority_needed:
            pr = int(input(f"Priority of P{i+1} (lower number = higher priority): "))
        else:
            pr = 0  # Default priority when not needed
        processes.append(Process(f"P{i+1}", at, bt, pr))

    gantt = []
    if choice == 1:
        gantt = fcfs(processes)
    elif choice == 2:
        gantt = preemptive(processes, "priority")
    elif choice == 3:
        gantt = preemptive(processes, "srtf")
    elif choice == 4:
        gantt = non_preemptive(processes, "priority")
    elif choice == 5:
        gantt = non_preemptive(processes, "sjf")
    elif choice == 6:
        q = int(input("Enter Quantum Time: "))
        gantt = round_robin(processes, q)

    avg_tat, avg_wt, avg_rt = calc_metrics(processes)

    # Compress Gantt chart - group consecutive same processes
    compressed_gantt = []
    time_points = [0]
    if gantt:
        compressed_gantt.append(gantt[0])
        for i in range(1, len(gantt)):
            if gantt[i] != gantt[i-1]:
                compressed_gantt.append(gantt[i])
                time_points.append(i)
        time_points.append(len(gantt))

    print("\nGantt Chart:", " -> ".join(compressed_gantt))
    print("Time Points:", " -> ".join(map(str, time_points)))
    
    print("\nDetailed Gantt Chart (each time unit):", " -> ".join(gantt))
    
    print("\nProcess\tAT\tBT\tPR\tCT\tTAT\tWT\tRT")
    for p in processes:
        print(f"{p.pid}\t{p.at}\t{p.bt}\t{p.pr}\t{p.ct}\t{p.tat}\t{p.wt}\t{p.rtime}")

    print(f"\nAverage TAT = {avg_tat:.2f}")
    print(f"Average WT  = {avg_wt:.2f}")
    print(f"Average RT  = {avg_rt:.2f}")