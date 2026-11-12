m = -1
while True:
    r = int(input())
    if r == -1:
        break
    if r > m:
        m = r
print(m)
