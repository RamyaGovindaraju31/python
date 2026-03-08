a = int(input())
b = int(input())

lcm = max(a, b)

while lcm % a != 0 or lcm % b != 0:
    lcm += 1

print(lcm)
