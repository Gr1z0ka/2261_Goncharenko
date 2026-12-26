n, m = map(int, input().split())
path = list(map(int, input().split()))

a = [[0] * n for _ in range(n)]
for i in range(m - 1):
    u, v = path[i] - 1, path[i + 1] - 1
    a[u][v] = 1
    a[v][u] = 1

for row in a:
    print(*row)
