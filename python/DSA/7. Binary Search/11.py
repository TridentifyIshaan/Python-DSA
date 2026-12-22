'''
> Date Created: 22/12/2026
> Dates of Update:
> Author: Ishaan Rastogi
> Purpose: To count occurrences in an sorted array
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''
def countOccurrence(arr,target):
    n = len(arr)
    first = last = -1
    for i in range(n):
        if arr[i] == target:
            if first == -1:
                first = i
            last = i
    if first == -1:
        return 0
    return last-first+1
print(countOccurrence([1,2,3,3,3,3,3,5,6,8,9,9,10],3))