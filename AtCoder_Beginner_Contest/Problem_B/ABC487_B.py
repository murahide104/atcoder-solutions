a, b = map(int, input().split())

cnt = 0
total = a
if 2*a > b:
    for _ in range(1, 10**6):
        cnt += 1
        if total >= b:
            print(cnt)
            break
        a = a / 2
        total += a
    else:
        print(-1)
else:
    print(-1)