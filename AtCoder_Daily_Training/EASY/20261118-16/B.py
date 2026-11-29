# month, day = map(int, input().split())
# five_festivals = {1:7, 3:3, 5:5, 7:7, 9:9}

# if month in five_festivals and day == five_festivals[month]:
#     print("Yes")
# else:
#     print("No")

check_day = tuple(map(int, input().split()))
five_festivals = ((1, 7), (3, 3), (5, 5), (7, 7), (9, 9))

print("Yes" if (check_day in five_festivals) else "No")