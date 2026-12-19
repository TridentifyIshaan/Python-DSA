'''
> Date Created: 19/12/2026
> Dates of Update:
> Author: Ishaan Rastogi
> Purpose: To find lower bound of the given element.
> Problem link:
    - https://www.geeksforgeeks.org/problems/implement-lower-bound/1
    - https://takeuforward.org/practice/dsa/lower-bound-
    - https://www.codechef.com/practice/course/binary-search/INTBINS01/problems/LOWERBOUND1
    - https://www.naukri.com/code360/problems/lower-bound_8165382
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

def lowerBound(arr,target):
    n = len(arr)
    lb = n
    l = 0
    r = n-1
    while l <= r:
        mid = (l+r)//2
        if arr[mid] >= target:
            lb = mid
            r = mid-1
        else:
            l = mid+1
    return lb
print(lowerBound([1,1,1,2,3,3,5,6,7,7,7,9,12,12,13], 1))