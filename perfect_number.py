n=28
i=1
total=0
while n>i:
    if n%i==0:
        total+=i
    i+=1
    
if total==n:
    print("perfect numver")
else:
    print("not a perfect number")
