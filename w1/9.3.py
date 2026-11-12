n, k, r = map(float, input().split())
d = 1
while n < r:
    n += n * (k / 100)
    d += 1
print(d)
