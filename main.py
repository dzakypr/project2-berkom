items = ['a','b','c','d']
initial_state = [2,1,1,1]
borrowing_state = [0,0,0,0]
records = []

def search_item_index(item):
    x = 0
    for i in items:
        if i == item:
            return x
        x += 1
    return -1

def borrow_items():
    index = -1
    while(index < 0):
        print(f"Which item do yout want to borrow {items}")
        items_want_to_borrow = input("Input items: ")
        index = search_item_index(items_want_to_borrow)
        if(index < 0):
            print("Item is not found")
            return
        if(initial_state[index] - borrowing_state[index] <= 0):
            print("Item is out of stock")
            return
        else:
            num_borrowed = int(input("How many your bowworing: "))
            if initial_state[index] - borrowing_state[index] - num_borrowed < 0:
                print("The intended number of borrowed item are not suffiecient")
                return
            name = input("Input Your Name: ")
            time_borrowed = input("Input time when you borrow the item: ")
            duration = input("Input duration borrowed: ")
            borrowing_state[index]+=num_borrowed
            records.append([items_want_to_borrow, name, time_borrowed, duration, num_borrowed])
            print("Borrowed items are succesfully recorded!")

def return_item():
    if len(records) == 0:
        print('No items are currently borrowed.\n')
        return
    item_to_return = input("Input item to return: ")
    name = input("Input name to return: ")

    for i in range(len(records)):
        if records[i][0] == item_to_return and records[i][1] == name:
            index = search_item_index(item_to_return)
            borrowing_state[index] -= records[i][4]
            print(f'Successfully returned {records[i][4]} of {item_to_return} from {name}.\n')
            records.pop(i)
            return
    print("Records not found!\n")

def check_schedule():
    print("Lab Stock\n")
    for i in range(len(items)):
        available = initial_state[i] - borrowing_state[i]
        print(f"Item {items[i]}: {available} available / {initial_state[i]} total")
    print("Schedule\n")
    if len(records) == 0:
        print('No active borrowing.')
    else:
        print(records)
        for r in records:
            print(f"Item: {r[0]} | Qty: {r[4]} | Name: {r[1]} | Time: {r[2]} | Duration: {r[3]}")
    print('--------------------------\n')

x = 1
while(x):
    print(f"List items in the lab: {items}")
    print(f"1. Borrow Item\n2. Return Item\n3. Check Schedule\n0. Exit")
    x = int(input("Input options: "))
    if(x == 1):
        borrow_items()
    elif(x == 2):
        return_item()
    elif(x == 3):
        check_schedule()


