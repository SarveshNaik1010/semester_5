import time
import random
import os

file_path = "input.txt"  # your input file

# -------------------- Global Flags --------------------
read_count = 0       # number of active readers
writing = False      # True if a writer is writing

# ---------------------- Load students dynamically ----------------------
def load_students():
    students = []
    if os.path.exists(file_path):
        with open(file_path, "r") as f:
            for line in f:
                if line.strip():
                    name, _ = line.strip().split(":")
                    students.append(name)
    return students

# ---------------------- Reader ----------------------
def reader(reader_id):
    global read_count, writing
    while writing:
        time.sleep(0.1)  # wait

    read_count += 1
    print(f"Reader {reader_id} started reading.")

    # Simulate reading
    time.sleep(random.uniform(0.5, 1.5))
    if os.path.exists(file_path):
        with open(file_path, "r") as f:
            data = f.read().strip()
        print(f"Reader {reader_id} is READING ->\n{data}\n")
    else:
        print(f"Reader {reader_id}: No marks file found.\n")

    read_count -= 1
    print(f"Reader {reader_id} finished reading.\n")

# ---------------------- Writer ----------------------
def writer(writer_id):
    global read_count, writing
    while read_count > 0 or writing:
        time.sleep(0.1)  # wait

    writing = True
    print(f"Writer {writer_id} started writing.")

    # Load current marks and students dynamically
    marks = {}
    students = load_students()
    if os.path.exists(file_path):
        with open(file_path, "r") as f:
            for line in f:
                if line.strip():
                    name, score = line.strip().split(":")
                    marks[name] = int(score)

    if not students:
        print(f"Writer {writer_id}: No students found. Skipping.\n")
        writing = False
        return

    # Pick a student randomly and update
    student = random.choice(students)
    increment = random.randint(1, 5)
    if student in marks:
        marks[student] += increment

    # Write updated marks back
    with open(file_path, "w") as f:
        for name, score in marks.items():
            f.write(f"{name}: {score}\n")

    # Show updated marks neatly
    print(f"Writer {writer_id} updated {student} by +{increment} marks.")
    with open(file_path, "r") as f:
        updated_data = f.read().strip()
    print(updated_data + "\n")

    writing = False
    print(f"Writer {writer_id} finished writing.\n")

# ---------------------- Main Simulation ----------------------
num_readers = 3
num_writers = 2
cycles = 2  # number of times each reader/writer attempts

# Create a queue of events (interleaved randomly)
events = []
for i in range(cycles):
    for r in range(1, num_readers+1):
        events.append(('reader', r))
    for w in range(1, num_writers+1):
        events.append(('writer', w))
random.shuffle(events)

# Process events sequentially but respecting "locks"
for event_type, id_ in events:
    if event_type == 'reader':
        reader(id_)
    else:
        writer(id_)

print("\n✅ Simulation finished. Check your input file for final marks.")
