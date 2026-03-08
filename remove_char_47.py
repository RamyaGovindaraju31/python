s = input("Enter string: ")
ch = input("Enter character to remove: ")

i = 0
res = ""

while i < len(s):
    if s[i] != ch:
        res += s[i]
    i += 1

print(res)
