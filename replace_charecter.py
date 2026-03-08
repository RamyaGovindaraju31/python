s='banana'
i=0
res=''
while i<len(s):
    if i%2==1:
        res+='*'
    else:
        res+=s[i]
    i+=1
print(res)
