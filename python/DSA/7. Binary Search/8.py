'''
> Date Created: 21/12/2026
> Dates of Update:
> Author: Ishaan Rastogi
> Purpose: To search insert position
> Problem link:
    - https://leetcode.com/problems/search-insert-position/
    - https://takeuforward.org/practice/dsa/search-insert-position
    - https://www.geeksforgeeks.org/problems/search-insert-position-of-k-in-a-sorted-array/1
    - https://www.codechef.com/practice/course/binary-search/INTBINS01/problems/INSERTPOS
    - https://www.naukri.com/code360/problems/algorithm-to-find-best-insert-position-in-sorted-array_839813
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

def searchInsert(arr,target):
    n = len(arr)
    lb = n
    l = 0
    r = n - 1
    while l <= r:
        mid = (l+r)//2
        if arr[mid] >= target:
            lb = mid
            r = mid - 1
        else:
            l = mid + 1
    return lb
print(searchInsert([1,3,4,5,8,9,14,15,19,20,21],2))