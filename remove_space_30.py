s = "hello world"
i = 0
res = ""
while i < len(s):
    if s[i] != " ":
        res += s[i]
    i += 1

print(res)
