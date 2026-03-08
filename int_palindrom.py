n=12321456
rem=0
result=0
original=n
while n>0:
    rem=n%10
    result=result*10+rem
    n=n//10
if original==result:
    print("palindrome")
else:
    print("not apalindrom")
