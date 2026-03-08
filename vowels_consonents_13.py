s="hello"
i=0
k=0
j=0
while i<len(s):
    if s[i] in 'aeiou':
        k+=1
    else:
        j+=1
    i+=1
print("vowels:",k)
print("consonent:",j)
