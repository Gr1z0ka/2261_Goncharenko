n = int(input())
names = [input().strip() for _ in range(n)]

lucky = [str(i + 1) for i in range(1, n - 1) if names[i - 1] == names[i + 1]]
print(' '.join(lucky) if lucky else -1)
