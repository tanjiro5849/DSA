from math import gcd
from collections import defaultdict

def max_points_on_line(points):
    n = len(points)
    if n <= 2:
        return n
    global_max = 1
    for i in range(n):
        slope_count = defaultdict(int)
        duplicates = 1
        local_max = 0
        x1, y1 = points[i]
        for j in range(i + 1, n):
            x2, y2 = points[j]
            dx = x2 - x1
            dy = y2 - y1
            if dx == 0 and dy == 0:
                duplicates += 1
                continue
            g = gcd(abs(dx), abs(dy))
            dx //= g
            dy //= g
            if dx < 0:
                dx, dy = -dx, -dy
            slope_count[(dy, dx)] += 1
            local_max = max(local_max, slope_count[(dy, dx)])
        global_max = max(global_max, local_max + duplicates)
    return global_max

points = [[1,1],[3,2],[5,3],[4,1],[2,3],[1,4]]
print(max_points_on_line(points))  # Output: 4