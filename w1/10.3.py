p = float(input())
c = 0

while True:
    t = float(input())
    if t == 0:
        break
    if t < p:
        c += 1
    p = t

print(c)
