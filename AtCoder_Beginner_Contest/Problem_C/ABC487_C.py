from collections import deque

n = int(input())
grid = [list(map(int, input().split())) for _ in range(n)]
h = len(grid)
w = len(grid[0])

queue = deque()
queue.append((0, 0, 1))
visited = [[False] * w for _ in range(h)]

directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

while queue:
    y, x, dist = queue.popleft()
    
    # ゴールしたかcheck
    if y == h - 1 and x == w - 1:
        print(dist)
        break    
    
    # 移動できるかcheckし、可能ならキューに追加
    for dy, dx in directions:
        ny = y + dy
        nx = x + dx
            
        # 範囲チェック
        if 0 <= ny < h and 0 <= nx < w:
            # 奇数偶数の条件 & 未訪問か
            if dist % 2 == 1:  # 奇数ターン
                if grid[ny][nx] < grid[y][x] and not visited[ny][nx]:
                    visited[ny][nx] = True
                    queue.append((ny, nx, dist + 1))
            else:  # 偶数ターン
                if grid[ny][nx] > grid[y][x] and not visited[ny][nx]:
                    visited[ny][nx] = True
                    queue.append((ny, nx, dist + 1))
else:
    print(-1)