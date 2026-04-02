def multiply_list(list1, list2):
	result = []
	for a, b in zip(list1, list2):
		result.append(a * b)
	return result
	
list1 = list(map(int, input("Enter first list: ").split()))
list2 = list(map(int, input("Enter second list: ").split()))
print("Multiplication of lists: ",multiply_list(list1, list2))
