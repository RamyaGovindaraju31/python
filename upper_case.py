s='string'
i=0
up=''
total=''
while i<len(s):
    up=chr(ord(s[i])-32)
    total+=up
    i+=1
print(total)
