n = int(input())
t = list(map(int, input().split()))

best = 0
cur = 0
for x in t:
    if x > 0:
        cur += 1
        best = max(best, cur)
    else:
        cur = 0

print(best)
