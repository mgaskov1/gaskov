n = int(input())

for i in range(2, n + 1):
    s = 1
    for j in range(2, int(i**0.5) + 1):
        if i % j == 0:
            s += j
            if j != i // j:
                s += i // j
    if s == i:
        print(i)
print()
