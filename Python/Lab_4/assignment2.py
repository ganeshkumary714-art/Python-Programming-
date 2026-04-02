r=int(input("row: "))
c=int(input("cols: "))
x=[]
for i in range(r):
	j=[]
	for k in range(c):
		ele1=int(input("enter ele: "))
		j.append(ele1)
	x.append(j)
print(x)
if r==c:
	tran=[]
	for i in range(r):
		t=[]
		for k in range(c):
			ele1=x[k][i]
			t.append(ele1)
		tran.append(t)
	print(tran)
else:
	print("ERROR")
	