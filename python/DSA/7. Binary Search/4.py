'''
> Date Created: 19/12/2026
> Dates of Update: 21/12/2026
> Author: Ishaan Rastogi
> Purpose: To find ceil of the given element.
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

def findCeil(arr,target):
    n = len(arr)
    ceil = -1 # return -1 instead of n when target is not found and lb to ceil
    l = 0
    r = n-1
    while l <= r:
        mid = (l+r)//2
        if arr[mid] >= target:
            ceil = mid
            r = mid-1
        else:
            l = mid+1
    return ceil
print(findCeil([1,1,1,2,3,3,5,6,7,7,7,9,12,12,13], 1))