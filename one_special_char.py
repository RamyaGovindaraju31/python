s='r@my@'
c=0
i=0
while i<len(s):
    if not('a'<=s[i]<='z' or 'A'<=s[i]<='Z' or '1'<=s[i]<='9'):
        c+=1
    i+=1
if c==1:
    print("having one special charector")
else:
    print("having zero or more special charector")
