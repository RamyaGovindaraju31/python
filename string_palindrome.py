s='madama'
i=0
res=''
while i<len(s):
    res=s[i]+res
    i+=1
if s==res:
    print("palindrome")
else:
    print("not apalindrom")
