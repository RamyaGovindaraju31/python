n=9474
tem=n
r=n
p=0
total=0
while n>0:
    n=n//10
    p+=1
print(p)
tem=r
while tem>0:
    rem=tem%10
    total=total+(rem**p)
    tem=tem//10
print(total)
if r==total:
    print("armstrong number")
else:
    print("not a armstrong number")
