n=input("enter the numbers")
nums=n.split()
result=[]
for num in nums:
    number=int(num)
    if number>100:
        result.append("over")
    else:
        result.append(number)
print("result:",result)
