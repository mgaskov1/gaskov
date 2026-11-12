x = int(input())
c = 0
for a in range(1, int((x / 2)**0.5) + 1):
    b2 = x - a**2
    b = int(b2**0.5)
    if b >= a and b**2 == b2:
        c += 1
print(c)
