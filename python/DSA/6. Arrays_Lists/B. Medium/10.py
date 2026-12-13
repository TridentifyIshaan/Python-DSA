'''
> Date Created: 13/12/2026
> Dates of Update: 
> Author: Ishaan Rastogi
> Purpose: To rearrange elements by sign when number of +ve & -ve numbers are equal in optimal way
> Problem Link:
    - https://leetcode.com/problems/rearrange-array-elements-by-sign/
    - https://takeuforward.org/practice/dsa/rearrange-array-elements-by-sign
    - https://neetcode.io/problems/rearrange-array-elements-by-sign/
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

arr = [5, 10, -3, -1, -10, 6]
def rearrange(arr):
    n = len(arr)
    res = [0] * n
    i = 0
    j = 1
    for k in range (n):
        if arr[k] >= 0:
            res[i] = arr[k]
            i += 2 
        else:
            res[j] = arr[k]
            j += 2
    return res
print(rearrange(arr))