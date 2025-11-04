SIZE = int(input("Enter the buffer SIZE: "))
buffer = [None] * SIZE
in_index = 0
out_index = 0
count = 0



def produce_item():
    """Simulate producing an item"""
    item = input("Enter item to produce: ")
    return item

def consume_item(item):
    """Simulate consuming an item"""
    print("Consumed:", item)



while True:
    print("\n--- Producer–Consumer Menu ---")
    print("1. Producer")
    print("2. Consumer")
    print("3. Show Buffer")
    print("4. Exit")
    choice = int(input("Enter choice: "))

    # -------- PRODUCER --------
    if choice == 1:
        item = produce_item()
        
        while count == SIZE:
            print("Buffer FULL → Producer waiting...")
            break  
        else:
            buffer[in_index] = item
            in_index = (in_index + 1) % SIZE
            count += 1
            print(f"Produced: {item}")

    # -------- CONSUMER --------
    elif choice == 2:
       
        while count == 0:
            print("Buffer EMPTY → Consumer waiting...")
            break 
        else:
            item = buffer[out_index]
            buffer[out_index] = None  
            out_index = (out_index + 1) % SIZE
            count -= 1
            consume_item(item)

    # -------- SHOW BUFFER --------
    elif choice == 3:
        print("\nBuffer:", buffer)
        print(f"in_index = {in_index}, out_index = {out_index}, count = {count}")

    # -------- EXIT --------
    elif choice == 4:
        print("Exiting program...")
        break

    else:
        print("Invalid choice! Try again.")
