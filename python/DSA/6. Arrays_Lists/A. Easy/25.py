'''
> Date Created: 11/12/2026
> Dates of Update: 19/12/2026
> Author: Ishaan Rastogi
> Purpose: To merge 2 sorted arrays with duplicates but in-place
> Problem Link:
    - https://leetcode.com/problems/merge-sorted-array
    - https://takeuforward.org/practice/dsa/merge-two-sorted-arrays-without-extra-space
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

# T.C = O(n+m)
# S.C = O(1)

arr1 = [1, 1, 1, 2, 4, 6, 7]
arr2 = [1, 2, 3, 6, 7, 8, 9, 10]
def union(arr1, arr2):
    n = len(arr1)
    m = len(arr2)
    # Padding with zeros
    for _ in range(m):
        arr1.append(0)
    # Setting all pointers to their respective last indices to merge from the end
    i = n - 1 # n-1 means last index of arr1
    j = m - 1
    k = n + m -1
    # Merge Backwards
    while i >= 0 and j >= 0:
        if arr1[i] > arr2[j]:
            arr1[k] = arr1[i]
            i-=1
        else:
            arr1[k] = arr2[j]
            j-=1
        k-=1
    # When only j is remaining
    while j >= 0:
        arr1[k] = arr2[j]
        j -= 1
        k -= 1
    return arr1
print(union(arr1, arr2))