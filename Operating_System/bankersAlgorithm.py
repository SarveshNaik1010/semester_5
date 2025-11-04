def read_int(prompt):
    while True:
        try:
            return int(input(prompt).strip())
        except Exception:
            print("  Invalid integer. Try again.")

def read_int_list(prompt, expected_len=None):
    while True:
        s = input(prompt).strip()
        parts = s.split()
        try:
            nums = [int(x) for x in parts]
        except Exception:
            print("  Invalid. Enter space-separated integers.")
            continue
        if expected_len is not None and len(nums) != expected_len:
            print(f"  Need exactly {expected_len} integers. You entered {len(nums)}.")
            continue
        return nums

def read_matrix(rows, cols, name="matrix"):
    print(f"Enter {name} ({rows} rows, each row {cols} integers, space-separated):")
    mat = []
    for i in range(rows):
        row = read_int_list(f" Row {i} >> ", expected_len=cols)
        mat.append(row)
    return mat

def calc_need(max_matrix, allocation):
    n = len(max_matrix)
    m = len(max_matrix[0])
    need = [[max_matrix[i][j] - allocation[i][j] for j in range(m)] for i in range(n)]
    return need

def print_matrix(label, processes, mat):
    print(f"\n{label}:")
    for i, r in enumerate(mat):
        print(f" {processes[i]}: {r}")

def bankers_algorithm(processes, available, max_matrix, allocation):
    n = len(processes)
    m = len(available)

    # Validate dimensions
    if any(len(row) != m for row in max_matrix) or any(len(row) != m for row in allocation):
        raise ValueError("Max/Allocation rows must each have length equal to number of resource types (m).")

    # Validate allocation <= max and non-negative
    for i in range(n):
        for j in range(m):
            if allocation[i][j] < 0 or max_matrix[i][j] < 0 or available[j] < 0:
                raise ValueError("Negative values are not allowed.")
            if allocation[i][j] > max_matrix[i][j]:
                raise ValueError(f"Invalid input: Allocation for {processes[i]} exceeds its Max for resource {j}.")

    # Calculate Need
    need = calc_need(max_matrix, allocation)

    # Print all matrices and Available
    print_matrix("Allocation Matrix", processes, allocation)
    print_matrix("Max Matrix", processes, max_matrix)
    print_matrix("Need Matrix", processes, need)
    print(f"\nAvailable: {available}")

    # Banker's safety algorithm
    finished = [False] * n
    safe_sequence = []
    work = available.copy()

    print("\n--- Finding Safe Sequence ---")
    while len(safe_sequence) < n:
        progressed = False
        for i in range(n):
            if not finished[i]:
                # Check if need[i] <= work (for all resources)
                if all(need[i][j] <= work[j] for j in range(m)):
                    # "Execute" process i: release its allocation
                    for j in range(m):
                        work[j] += allocation[i][j]
                    finished[i] = True
                    safe_sequence.append(processes[i])
                    progressed = True
                    print(f" {processes[i]} can execute -> Available becomes: {work}")
                    break
        if not progressed:
            break

    if len(safe_sequence) == n:
        print(f"\nSafe Sequence found: {' -> '.join(safe_sequence)}")
        print("✅ System is in SAFE state (No Deadlock).")
    else:
        remaining = [processes[i] for i in range(n) if not finished[i]]
        print("\n❌ No Safe Sequence Found - UNSAFE / Deadlock possible!")
        print(f"Remaining processes that cannot execute now: {remaining}")
    print("\n" + "="*60 + "\n")

def main():
    print("Banker's Algorithm (user input for all values)\n")
    while True:
        n = read_int("Enter number of processes (n): ")
        if n <= 0:
            print("  n must be a positive integer.")
            continue
        m = read_int("Enter number of resource types (m): ")
        if m <= 0:
            print("  m must be a positive integer.")
            continue

        processes = [f"P{i}" for i in range(n)]
        available = read_int_list(f"Enter Available vector (m={m}) - space-separated: ", expected_len=m)
        max_matrix = read_matrix(n, m, name="Max matrix")
        allocation = read_matrix(n, m, name="Allocation matrix")

        try:
            bankers_algorithm(processes, available, max_matrix, allocation)
        except Exception as e:
            print("Error:", e)
            print("Please re-enter the inputs for this case.\n")
            continue

        again = input("Run another case? (y/n): ").strip().lower()
        if again != 'y':
            print("Exiting.")
            break

if __name__ == "__main__":
    main()
