'''
> Date Created: 19/12/2026
> Dates of Update:
> Author: Ishaan Rastogi
> Purpose: To find floor and ceil (values not index) of the given element.
> Problem link:
    - https://takeuforward.org/practice/dsa/floor-and-ceil-in-sorted-array
    - https://www.codechef.com/practice/course/binary-search/INTBINS01/problems/FLOORCEIL
    - https://www.codechef.com/learn/course/binary-search-new/BINARYSP06/problems/FLOORCEIL
    - https://www.naukri.com/code360/problems/ceiling-in-a-sorted-array_1825401
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

def lowerBound(arr,target):
    n = len(arr)
    floor = ceil = -1
    l = 0
    r = n-1
    while l <= r:
        mid = (l+r)//2
        if arr[mid] < target:
            floor = arr[mid]
            l = mid+1
        elif arr[mid] > target:
            ceil = arr[mid]
            r = mid-1
        else:
            return [arr[mid], arr[mid]]
    return [floor, ceil]
print(lowerBound([3, 4, 4, 7, 8, 10], 5))