'''def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    else:
        pivot = arr[-1]
        left = [x for x in arr[:-1] if x <= pivot]
        right = [x for x in arr[:-1] if x > pivot]
        return quick_sort(left) + [pivot] + quick_sort(right)

# Example usage
arr = [10, 7, 8, 9, 1, 5]
sorted_arr = quick_sort(arr)
print("Sorted array:", sorted_arr)
'''

import random

def quick(arr):
    if len(arr)<=1:
        return arr
    else:
        pi = arr[-1]
        less = [x for x in arr[:-1] if x<= pi]
        great = [x for x in arr[:-1] if x>= pi]
        return quick(less) + [pi] + quick(great)

# User input array 
arr = list(map(int, input("Enter numbers separated by spaces: ").split()))
print(type(arr))
print(quick(arr))


# Generate a random list of 10 integers between 1 and 100
arr = [random.randint(1, 100) for _ in range(10)]
print("Random array:", arr)
print(type(arr))
print("Sorted array : ", quick(arr))


 