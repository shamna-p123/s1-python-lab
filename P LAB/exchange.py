n=input("enter a string")
if len(n)<=1:
    result=n
else:
    result=n[-1]+n[1:-1]+n[0]
print("modified string",result)

