n = int(input())
e = 1
k=0
while k!=1:
    v = e ** 3
    if v > n:
        break
    print(v, end=" ")
    e += 1
print()
