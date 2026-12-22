'''
> Date Created: 22/12/2026
> Dates of Update:
> Author: Ishaan Rastogi
> Purpose: To count occurrences in an sorted array in an optimal way
> Problem link:
    - https://www.geeksforgeeks.org/problems/number-of-occurrence2259/1
    - https://takeuforward.org/practice/dsa/count-occurrences-in-a-sorted-array
    - https://www.naukri.com/code360/problems/occurrence-of-x-in-a-sorted-array_630456
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''
def countOccurrence(arr,target):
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
        return 0
    ub = upperBound(arr,target)
    return ub - lb
print(countOccurrence([1,2,3,3,3,3,3,5,6,8,9,9,10],3))