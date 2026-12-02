# query = int(input())

# box = []

# for _ in range(query):
#     prefix, suffix = map(int, input().split())
    
#     if prefix == 1:
#         box.append(suffix)
#     elif prefix == 2:
#         print(box[-suffix])

query = int(input())

box = []

for _ in range(query):
    query_type, value = map(int, input().split())
    
    if query_type == 1:
        box.append(value)
    elif query_type == 2:
        print(box[-value])
