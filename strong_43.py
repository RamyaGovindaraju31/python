n=145
i=n
fact=1
total=0
rem=0
while n>0:
    rem=n%10
    fact=fact*rem
    total=total+fact
    n//=10
print(total)
if n==total:
    print("strong number")
else:
    print("not a strong number")
