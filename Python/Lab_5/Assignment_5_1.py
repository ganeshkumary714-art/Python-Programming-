def sum_of_list(numbers):
    return sum(numbers)   

user_input = input("Enter numbers separated by space: ")

num_list = [int(x) for x in user_input.split()]

result = sum_of_list(num_list)

print("Sum of the list is:", result)
