'''
> Date Created: 12/12/2026
> Dates of Update: 13/12/2026
> Author: Ishaan Rastogi
> Purpose: To find maximum subarray sum in optimal way
> Problem Link:
    - https://leetcode.com/problems/maximum-subarray/
    - https://www.geeksforgeeks.org/problems/kadanes-algorithm-1587115620/1
    - https://www.naukri.com/code360/problems/maximum-subarray-sum_630526
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

arr = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
def maxSum(arr):
    n = len(arr)
    Max = float("-inf")
    total = 0
    for i in range(n):
        total += arr[i]
        Max = max(Max,total)
        if total < 0:
            total = 0
    return Max 
print(maxSum(arr))