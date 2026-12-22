'''
> Date Created: 22/12/2026
> Dates of Update:
> Author: Ishaan Rastogi
> Purpose: To find minimum in rotated sorted array in an optimal way
> Problem link:
    - https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/
    - https://takeuforward.org/practice/dsa/find-minimum-in-rotated-sorted-array
    - https://www.geeksforgeeks.org/problems/minimum-element-in-a-sorted-and-rotated-array3611/1
    - https://www.codechef.com/practice/course/binary-search/INTBINS01/problems/MINROTSORTED
    - https://www.naukri.com/code360/problems/rotated-array_1093219
    - https://neetcode.io/problems/find-minimum-in-rotated-sorted-array/question
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

def findMin(arr):
    n = len(arr)
    Min = float("inf")
    l = 0
    r = n-1
    while l<=r:
        mid = (l+r)//2
        if arr[mid] <= arr[r]:
            Min = min(Min,arr[mid])
            r = mid-1
        else:
            Min = min(Min,arr[l])
            l = mid+1
    return Min
print(findMin([7,8,9,1,2,3,4]))