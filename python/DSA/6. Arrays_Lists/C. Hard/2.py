'''
> Date Created: 15/12/2026
> Dates of Update: 
> Author: Ishaan Rastogi
> Purpose: To perform 3Sum in better way
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

def threeSum(arr):
    n = len(arr)
    result = set()
    for i in range(n):
        s = set()
        for j in range(i + 1, n):
            k = -(arr[i] + arr[j])
            if k in s:
                temp = [arr[i], arr[j], k] 
                temp.sort()
                result.add(tuple(temp))
            s.add(arr[j])
    return [list(ans) for ans in result]
print(threeSum([-1, 0, 1, 2, -1, 4]))