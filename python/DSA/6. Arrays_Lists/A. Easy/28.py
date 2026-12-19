'''
> Date Created: 11/12/2026
> Dates of Update: 19/12/2026
> Author: Ishaan Rastogi
> Purpose: To find missing number in array using dictionary
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

arr = [9, 6, 4, 2, 3, 5, 7, 0, 1]

def findMissing(arr):
    n = len(arr)
    dict = {}
    for i in range(n+1):
        dict[i] = 0
    for i in arr:
        dict[i] = 1
    for k, v in dict.items():
        if v == 0:
            return k
print(findMissing(arr))