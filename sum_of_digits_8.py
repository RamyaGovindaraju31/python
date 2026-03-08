n=1234
total=0
while n>0:
    rem=n%10
    total+=rem
    n//=10
print(total)
