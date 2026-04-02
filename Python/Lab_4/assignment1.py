r1=int(input("row: "))
c1=int(input("cols: "))
x1=[]
for i in range(r1):
	j=[]
	for k in range(c1):
		ele1=int(input("enter ele: "))
		j.append(ele1)
	x1.append(j)
print("matrix 1 : ",x1)
r2=int(input("row: "))
c2=int(input("cols: "))
x2=[]
for i in range(r2):
	j=[]
	for k in range(c2):
		ele1=int(input("enter ele: "))
		j.append(ele1)
	x2.append(j)
print("matrix 2 : ",x2)
if c1==r2:
	multi=[]
	for i in range(r1):
		m=[]
		for j in range(c2):
			ele1=0
			for k in range(c1):
				ele1+=x1[i][k]*x2[k][j]
			m.append(ele1)
		multi.append(m)
	print("resultant matrix = ",multi)
else:
	print("ERROR")
