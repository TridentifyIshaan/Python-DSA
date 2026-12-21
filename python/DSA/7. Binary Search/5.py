'''
> Date Created: 19/12/2026
> Dates of Update: 21/12/2026
> Author: Ishaan Rastogi
> Purpose: To find upper bound of the given element.
> Problem Link:
    - https://www.naukri.com/code360/problems/implement-upper-bound_8165383
    - https://www.geeksforgeeks.org/problems/implement-upper-bound/1
    - https://www.codechef.com/practice/course/binary-search/INTBINS01/problems/UPPERBOUND1
    - https://www.codechef.com/learn/course/binary-search-new/BINARYSP06/problems/UPPERBOUND1
    - https://takeuforward.org/practice/dsa/upper-bound
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

def upperBound(arr,target):
    n = len(arr)
    ub = n # change lb to ub
    l = 0
    r = n-1
    while l <= r:
        mid = (l+r)//2
        if arr[mid] > target: # removed = sign
            ub = mid
            r = mid-1
        else:
            l = mid+1
    return ub
print(upperBound([1,1,1,2,3,3,5,6,7,7,7,9,12,12,13], 1))