row=int(input("Enter the number of row: "))
column=int(input("Enter the number of column: "))
if(row<0 or column<0):
    print("invalid input")
    exit()
mat=[]
for i in range(row):
    print(f"Enter the elements of row {i+1} :")
    z=[]
    for j in range(column):
        num=int(input("Enter The value: "))
        z.append(num)
    mat.append(z)
print("Original Matrix: ")
for i in mat:
	print(i)

#calculating mean
mean = []
for j in range(column):
    column_sum = 0
    for i in range(row):
        column_sum += mat[i][j]
    mean.append(column_sum / row)

print("The mean matrix is:")
print(mean)

#calculating variance
var=[]
for j in range(column):
    z=0
    for i in range(row):
         z+=(mat[i][j] - mean[j])**2
    var.append(z/row)
    
print("The variance matrix is: ")
print(var)
    
#calculating co-variance
covar=[]
for i in range(column):
	x=[]
	for j in range(column):
		t=0
		for k in range(row):
			t += (mat[k][i]-mean[i])*(mat[k][j]-mean[j])
		x.append(t/row)
	covar.append(x)
	
print("The covariance matrix is: ")
for i in covar:
	print(i)
	
#calculating co-relation
co_rel=[]
for i in range(column):
	x=[]
	for j in range(row):
		if(var[i]==0 or var[j]==0):
			x.append(0)
		else:
			el=(covar[i][j]/(var[i]**0.5)*((var[j]**0.5)))
			x.append(el)
	co_rel.append(x)
	
print("The co-relation matrix is: ")
for i in co_rel:
	print(co_rel)
