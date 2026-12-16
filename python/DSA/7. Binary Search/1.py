'''
> Date Created: 17/12/2026
> Dates of Update: 
> Author: Ishaan Rastogi
> Purpose: To perform binary search using iterative approach
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

def binarySearch(arr,target):
    l = 0
    r = len(arr) - 1
    while l <= r:
        mid = (l+r)//2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            l = mid + 1
        else:
            r = mid - 1
    return -1
print(binarySearch([2, 4, 6, 7, 9, 11, 18, 19], 6))