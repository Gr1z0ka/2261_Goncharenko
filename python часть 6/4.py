n = int(input())
a = [0] + list(map(int, input().split()))

path = []
x = 1
while True:
    path.append(x)
    if a[x] == 0:
        break
    x = a[x]

path = path + path[-2::-1]
print(*path)
