n=1221
p=0
rem=0
while n>0:
    rem=n%10
    print(rem,end='')
    n=n//10
    print(n)
    p=rem
    print(p)
if p==rem:
        print("its palendrom",p)
else:
        print("not a palindrom")
    
