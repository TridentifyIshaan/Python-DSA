'''
> Date Created: 21/12/2026
> Dates of Update: 22/12/2026
> Author: Ishaan Rastogi
> Purpose: To find first (lower bound) & last (upper bound) position of an element in optimal way
> Problem link:
    - https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array/
    - https://www.geeksforgeeks.org/problems/first-and-last-occurrences-of-x3116/1
    - https://takeuforward.org/practice/dsa/first-and-last-occurrence
    - https://www.naukri.com/code360/problems/first-and-last-position-of-an-element-in-sorted-array_1082549
    - https://www.naukri.com/code360/problems/first-and-last-position-of-an-element-in-sorted-array_839724
    - https://www.codechef.com/practice/course/binary-search/INTBINS01/problems/FIRSTNDLAST
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''
def searchRange(arr,target):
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

    lb = lowerBound(arr,target)
    if lb == len(arr) or arr[lb] != target:
        return [-1,-1]
    ub = upperBound(arr,target)
    return [lb,ub-1]

print(searchRange([1,1,1,2,3,3,5,6,7,7,7,9,12,12,13], 1))