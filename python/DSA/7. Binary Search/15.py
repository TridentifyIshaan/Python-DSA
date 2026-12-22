'''
> Date Created: 22/12/2026
> Dates of Update:
> Author: Ishaan Rastogi
> Purpose: To search in a rotated sorted array with duplicates in an optimal way
> Problem link:
    - https://leetcode.com/problems/search-in-rotated-sorted-array-ii/
    - https://takeuforward.org/practice/dsa/search-in-rotated-sorted-array-2
    - https://www.geeksforgeeks.org/problems/search-in-rotated-array-2/1
    - https://www.naukri.com/code360/problems/search-in-a-rotated-sorted-array-ii_7449547
    - https://neetcode.io/problems/search-in-rotated-sorted-array-ii/question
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
            return True
        if arr[l] == arr[mid] == arr[r]:
            l+=1
            r-=1
            continue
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
    return False
print(search([7,7,7,7,7,7,7,1,2,3,4,5,7,7],1))