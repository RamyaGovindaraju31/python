n=1232442321
original=n
rev=0
while n>0:
    rem=n%10
    rev=rev*10+rem
    n=n//10
if rev==original:
    print("palindrome")
else:
    print("not a palindrom")
    
