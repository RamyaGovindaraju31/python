s='programming'
i=0
res=''
while i<len(s):
    if s[i] not in res:
        res+=s[i]
    i+=1
print(res)
