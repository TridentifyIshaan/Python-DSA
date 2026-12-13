'''
> Date Created: 13/12/2026
> Dates of Update: 
> Author: Ishaan Rastogi
> Purpose: To find length of longest consecutive sequence
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

arr = [1, 99, 101, 98, 2, 5, 3, 100, 1, 1]
def longestConsecutive(arr):
    n = len(arr)
    max_count = 0
    for i in range(n):
        j = arr[i]
        count = 1
        while j+1 in arr:
            count+=1
            j+=1
        max_count = max(max_count,count)
    return max_count
print(longestConsecutive(arr))      