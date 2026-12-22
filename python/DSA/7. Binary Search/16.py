'''
> Date Created: 22/12/2026
> Dates of Update:
> Author: Ishaan Rastogi
> Purpose: To find minimum in rotated sorted array
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

def findMin(arr):
    n = len (arr)
    Min = float("inf")
    for i in range(n):
        Min = min(Min,arr[i])
    return Min
print(findMin([4,5,7,0,1,2]))