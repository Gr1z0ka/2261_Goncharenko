n = int(input())
a = list(map(int, input().split()))

mx = a[0]
cnt = 0
for x in a:
    if x > mx:
        mx = x
        cnt = 1
    elif x == mx:
        cnt += 1
    print(mx, cnt, end=' ')
