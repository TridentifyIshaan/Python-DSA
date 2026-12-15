'''
> Date Created: 15/12/2026
> Dates of Update: 
> Author: Ishaan Rastogi
> Purpose: To perform 3Sum
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

def threeSum(arr):
    n = len(arr)
    s = set()
    for i in range(n):
        for j in range(i + 1, n):
            for k in range(j + 1, n):
                if arr[i] + arr[j] + arr[k] == 0:
                    temp = [arr[i], arr[j], arr[k]] 
                    temp.sort()
                    s.add(tuple(temp))
    return [list(ans) for ans in s]
print(threeSum([-1, 0, 1, 2, -1, 4]))