n = int(input())
v = list(map(int, input().split()))
T = min(v)
print(sum(x - T for x in v[:v.index(T)]))
