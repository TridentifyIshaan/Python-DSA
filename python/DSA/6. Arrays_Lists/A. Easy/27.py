'''
> Date Created: 11/12/2026
> Dates of Update: 19/12/2026
> Author: Ishaan Rastogi
> Purpose: To find missing number in array
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

arr = [9, 6, 4, 2, 3, 5, 7, 0, 1]

def findMissing(arr):
    n = len(arr)
    for i in range(n+1):
        if i not in arr:
            return i
print(findMissing(arr))