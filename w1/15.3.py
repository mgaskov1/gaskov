n = int(input())

if n >= 2:
    print(2, end=" ")

for i in range(3, n + 1, 2):
    p = True
    for j in range(3, int(i**0.5) + 1):
        if i % j == 0:
            p = False
            break
    if p:
        print(i)
print()
