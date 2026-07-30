n=int(input("Enter a number: "))
temp=n
def isArmstrong(num):
    p=len(str(num))
    sum=0                       
    while num!=0:
        d=num%10
        sum=sum+d**(p)
        num=num//10
    if sum==temp:
        return "is armstrong number"
    else:
        return "not armstrong number"
print(isArmstrong(n))