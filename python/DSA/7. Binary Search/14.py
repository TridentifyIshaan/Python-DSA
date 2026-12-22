'''
> Date Created: 22/12/2026
> Dates of Update:
> Author: Ishaan Rastogi
> Purpose: To search in a rotated sorted array without duplicates in an optimal way
> Problem link:
    - https://leetcode.com/problems/search-in-rotated-sorted-array/
    - https://www.geeksforgeeks.org/problems/search-in-a-rotated-array4618/1
    - https://takeuforward.org/practice/dsa/search-in-rotated-sorted-array-i
    - https://neetcode.io/problems/find-target-in-rotated-sorted-array/question
    - https://www.naukri.com/code360/problems/search-in-rotated-sorted-array_630450
    - https://www.naukri.com/code360/problems/maximum-sum-rectangle_1082554
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

def search(arr,target):
    n = len(arr)
    l = 0
    r = n-1
    while l<=r:
        mid = (l+r)//2
        if arr[mid] == target:
            return mid
        if arr[mid] <= arr[r]:
            if arr[mid] <= target <= arr[r]:
                l = mid+1
            else:
                r = mid-1
        else:
            if arr[l] <= target <= arr[mid]:
                r = mid-1
            else:
                l = mid+1
    return -1
print(search([17,18,20,1,3,4,5,7,8,10,11,13,14,16],4))