def multiply(n):
    p=1
    for num in n:
        p=p*num
    return p
    
print(multiply([]))
print(multiply([2,3,4]))
print(multiply([5,10]))
print(multiply([7]))

