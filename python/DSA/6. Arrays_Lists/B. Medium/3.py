'''
> Date Created: 12/12/2026
> Dates of Update: 
> Author: Ishaan Rastogi
> Purpose: To find maximum subarray sum
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

arr = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
def maxSum(arr):
    n = len(arr)
    Max = float("-inf")
    for i in range(n):
        total = 0
        for j in range(i,n):
            total += arr[j]
            Max = max(Max,total)
    return Max
print(maxSum(arr))