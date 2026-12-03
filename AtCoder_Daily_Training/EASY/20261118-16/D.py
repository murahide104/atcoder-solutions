# ring_max_number, query_count = map(int, input().split())
# left_hand_index = 1
# right_hand_index = 2

# move_count = 0

# for _ in range(query_count):
#     hand, goal_number = input().split()
#     goal_number = int(goal_number)
    
#     if hand == "L":
#         if left_hand_index < goal_number:
#             if left_hand_index < right_hand_index < goal_number:
#                 move_count += ring_max_number - goal_number + left_hand_index
#                 left_hand_index = goal_number
#             else:
#                 move_count += goal_number - left_hand_index
#                 left_hand_index = goal_number

#         elif left_hand_index > goal_number:
#             if left_hand_index > right_hand_index > goal_number:
#                 move_count += ring_max_number - left_hand_index + goal_number
#                 left_hand_index = goal_number
#             else:
#                 move_count += left_hand_index - goal_number
#                 left_hand_index = goal_number

#     elif hand == "R":
#         if right_hand_index < goal_number:
#             if right_hand_index < left_hand_index < goal_number:
#                 move_count += ring_max_number - goal_number + right_hand_index
#                 right_hand_index = goal_number
#             else:
#                 move_count += goal_number - right_hand_index
#                 right_hand_index = goal_number

#         elif right_hand_index > goal_number:
#             if right_hand_index > left_hand_index > goal_number:
#                 move_count += ring_max_number - right_hand_index + goal_number
#                 right_hand_index = goal_number
#             else:
#                 move_count += right_hand_index - goal_number
#                 right_hand_index = goal_number

# print(move_count)


# 同じ処理はまとめたバージョン
def move_hand(current_index, goal_number, other_hand_index):
    if current_index < goal_number:
        if current_index < other_hand_index < goal_number:
            return ring_max_number - goal_number + current_index
        else:
            return goal_number - current_index

    elif current_index > goal_number:
        if current_index > other_hand_index > goal_number:
            return ring_max_number - current_index + goal_number
        else:
            return current_index - goal_number
    else:
        return 0

ring_max_number, query_count = map(int, input().split())
left_hand_index = 1
right_hand_index = 2

move_count = 0

for _ in range(query_count):
    hand, goal_number = input().split()
    goal_number = int(goal_number)
    
    if hand == "L":
        move_count += move_hand(left_hand_index, goal_number, right_hand_index)
        left_hand_index = goal_number
    elif hand == "R":
        move_count += move_hand(right_hand_index, goal_number, left_hand_index)
        right_hand_index = goal_number

print(move_count)