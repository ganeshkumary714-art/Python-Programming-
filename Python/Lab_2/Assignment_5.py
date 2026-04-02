my_list = [10, 20, 30, 40, 50]

item = int(input("Enter the item to search: "))

if item in my_list:
    print(f"{item} is found in the list.")
else:
    print(f"{item} is not found in the list.")
