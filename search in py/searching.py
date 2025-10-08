# #  RECURSIVE LINEAR SEARCH 
# def myfun(arr, goal, index=0):
#     if index >= len(arr):
#         return "Unable to found"
    
#     if arr[index] == goal:
#         return index
    
#     return myfun(arr, goal, index + 1)

# arr = [i for i in range(1, 100, 1)]
# num = int(input("Enter No. to know Index : "))   
# print(myfun(arr, num))

# # BINARY SEARCH

# def myfun(arr, key):
#     low = 0
#     high = len(arr) - 1
#     while low <= high:
#         mid = (low + high) // 2
#         if arr[mid] == key:
#             return mid
#         elif arr[mid] < key:
#             low = mid + 1
#         else:
#             high = mid - 1
#     return "not found"

# arr = [i for i in range  (1, 1000, 1)]
# num = int(input("Enter No. to know Index : "))   
# result = myfun(arr, num )
# print("Enter found at index : " if result != "Unable to found " else "Element not found : " , result )

# # RECURSIVE BINARY SEARCH

# def search(arr, low, high, key):
#     if low > high :
#         return " Not found"
#     mid = (low + high)//2
#     if arr[mid] == key :
#         return mid
#     elif key < arr[mid]:
#         return search(arr, low, mid-1, key)
#     else:
#         return search(arr, mid+1, high, key)
    
# arr = [i for i in range  (0, 1000, 5)]
# key = int(input("Enter No. to know Index : "))   
# print("Enter found at index : " if (result := search(arr, 0, len(arr)-1, key)) != " Not found" else "Element  : ", result)

# # LINEAR SEARCH 

# def linear_search(arr, target):
#     for index in range(len(arr)):
#         if arr[index] == target:
#             return index 
#     return "Not found"
    
# arr = [i for i in range (0, 100,2)]
# num = int(input("Enter number to search :"))
# print(linear_search(arr, num))

import sys

def prim_mst(graph):
    V = len(graph)
    key = [sys.maxsize] * V
    parent = [-1] * V
    mstSet = [False] * V

    key[0] = 0  # Start from vertex 0

    for _ in range(V):
        # Pick the vertex with min key value not in MST
        min_key = sys.maxsize
        u = -1
        for v in range(V):
            if not mstSet[v] and key[v] < min_key:
                min_key = key[v]
                u = v

        mstSet[u] = True

        # Update key values for adjacent vertices
        for v in range(V):
            if graph[u][v] != 0 and not mstSet[v] and graph[u][v] < key[v]:
                key[v] = graph[u][v]
                parent[v] = u

    # Print MST
    total_cost = 0
    print("Edge \tWeight")
    for i in range(1, V):
        print(f"{parent[i]} - {i} \t{graph[i][parent[i]]}")
        total_cost += graph[i][parent[i]]

    print(f"Minimum Cost of Spanning Tree: {total_cost}")


# Example graph (adjacency matrix)
graph = [
    [0, 2, 0, 6, 0],
    [2, 0, 3, 8, 5],
    [0, 3, 4, 0, 7],
    [6, 8, 0, 0, 9],
    [0, 5, 7, 9, 0]
]
'''Node 0 connects to:

Node 1 (weight 2)
Node 3 (weight 6)
Node 1 connects to:

Node 0 (weight 2)
Node 2 (weight 3)
Node 3 (weight 8)
Node 4 (weight 5)
Node 2 connects to:

Node 1 (weight 3)
Node 2 (weight 4) (self-loop, usually ignored)
Node 4 (weight 7)
Node 3 connects to:

Node 0 (weight 6)
Node 1 (weight 8)
Node 4 (weight 9)
Node 4 connects to:

Node 1 (weight 5)
Node 2 (weight 7)
Node 3 (weight 9)
    2         3
  (0)---(1)--------(2)
   |     | \       /
   |     |  \5    /
   |     |   \   /
   6     8    (4)
   |           |
  (3)----------+
        9
'''
prim_mst(graph)
