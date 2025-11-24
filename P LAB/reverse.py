def read_n():
    n=int(input("enter a four digit number"))
    if n <1000:
        print("please enter four digit number")
    else:
        
        reverse_n=reverse(n)
        print("original number:",n)
        print("reversed number:",reverse_n)
        
def reverse(n):
    reverse=0
    while n>0:
        digit=n%10
        reverse=reverse*10+digit
        n//=10
    return reverse
read_n()


