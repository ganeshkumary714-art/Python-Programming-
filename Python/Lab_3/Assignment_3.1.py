rows = int(input("Enter number of row: "))
cols = int(input("Enter number of columns: "))

print("Enter element of Matrix A: ")
A = [[int(input(f"A[{i}][{j}]: ")) for j in range(cols)] for i in range(rows)]

print("Enter elements of Matrix B: ")
B = [[int(input(f"B[{i}][{j}]: ")) for j in range(cols)] for i in range(rows)]

sum_matrix = [[A[i][j] + B[i][j] for j in range(cols)] for i in range(rows)]

diff_matrix = [[A[i][j] - B[i][j] for j in range (cols)] for i in range(rows)]

print("\nMatrix A:", *A, sep="\n")
print("\nMatrix B:", *B, sep="\n")
print("\nA + B =", *sum_matrix, sep="\n")
print("\nA - B =", *diff_matrix, sep="\n") 
