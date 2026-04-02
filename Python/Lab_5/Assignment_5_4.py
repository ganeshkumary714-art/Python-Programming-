def Factorial(n):
	if n==0 or n==1:
		return 1
	else:
		return n*Factorial(n-1)
		
num=int(input("Enter a number:\n"))
print(f"The factorial of {num} is {Factorial(num)}")

