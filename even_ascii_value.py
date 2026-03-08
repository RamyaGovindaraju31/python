s='string'
i=0
total=''
asc=0
while i<len(s):
    asc=ord(s[i])
    if asc%2==0:
        total+=s[i]
    i+=1
print(total)
