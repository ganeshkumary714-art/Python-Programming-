#program to Calculate Mean and Variance Matrix using loops and list

rows = int(input("Enter number of rows: "))
cols = int(input("Enter number of colums: "))

print("Enter elements row by row:")
matrix = []
for i in range(rows):
    row = []
    for j in range(cols):
        val = float(input(f"Elemt [{i}][{j}]: "))
        row.append(val)
    matrix.append(row)

means = []
for j in range(cols):
    col_sum = 0
    for i in range(rows):
        col_sum += matrix[i][j]
    means.append(col_sum / rows)

variances = []
for j in range(cols):
    var_sum = 0
    for i in range(rows):
        var_sum += (matrix[i][j] - means[j]) ** 2
    variances.append(var_sum / rows)

mean_matrix = []
variances_matrix = []

for i in range(rows):
    mean_row = []
    var_row = []
    for j in range(cols):
        mean_row.append(means[j])
        var_row.append(variances[j])
    mean_matrix.append(mean_row)
    variances_matrix.append(var_row)

print("\nOriginal Matrix:")
for row in matrix:
    print(row)

print("\nMean Matrix:")
for row in mean_matrix:
    print(row)

print("\nVariance Matrix:")
for row in variances_matrix:
    print(row)   
