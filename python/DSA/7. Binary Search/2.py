'''
> Date Created: 17/12/2026
> Dates of Update: 19/12/2026
> Author: Ishaan Rastogi
> Purpose: To perform binary search using recursive approach
> Problem link:
    - https://leetcode.com/problems/binary-search/
    - https://www.geeksforgeeks.org/problems/who-will-win-1587115621/1
    - https://www.naukri.com/code360/problems/binary-search_972
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

target = 6
arr = [2, 4, 6, 7, 9, 11, 18, 19]
def binarySearch(arr,l,r):
    if l > r:
        return -1
    mid = (l+r)//2
    if arr[mid] == target:
        return mid
    elif arr[mid] < target:
        return binarySearch(arr, mid+1, r)
    else:
        return binarySearch(arr, l, mid-1)
print(binarySearch(arr, 0, len(arr)-1))

class Solution:
    def search(self, nums: list[int], target: int) -> int:
        def binarySearch(l, r):
            if l > r:
                return -1
            mid = (l + r) // 2
            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                return binarySearch(mid + 1, r)
            else:
                return binarySearch(l, mid - 1)

        return binarySearch(0, len(nums) - 1)