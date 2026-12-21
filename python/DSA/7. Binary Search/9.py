'''
> Date Created: 21/12/2026
> Dates of Update:
> Author: Ishaan Rastogi
> Purpose: To find first (lower bound) & last (upper bound) position of an element
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

def searchRange(arr, target):
    n = len(arr)
    first = last = -1 # Constraint in LC question
    for i in range(n):
        if arr[i] == target:
            if first == -1:
                first = i
            last = i
    return [first,last]
print(searchRange([1,1,1,2,3,3,5,6,7,7,7,9,12,12,13], 1))