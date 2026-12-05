# present_count_total, present_get_range = map(int, input().split())
# present_indexes = sorted(map(int, input().split()))

# max_get_count = 0
# for i in present_indexes:
#     get_count = 0
#     for j in present_indexes:
#         if i <= j <= i + present_get_range - 1:
#             get_count += 1
#     max_get_count = max(max_get_count, get_count)

# print(max_get_count)

import bisect

present_count_total, present_get_range = map(int, input().split())
present_indexes = sorted(map(int, input().split()))

max_get_count = 0
for i in present_indexes:
    get_count = 0
    left = bisect.bisect_left(present_indexes, i)
    right = bisect.bisect_right(present_indexes, i + present_get_range - 1)
    get_count = right - left
    max_get_count = max(max_get_count, get_count)

print(max_get_count)