'''
> Date Created: 11/12/2026
> Dates of Update: 19/12/2026
> Author: Ishaan Rastogi
> Purpose: To merge 2 sorted arrays with duplicates
> Problem Link:
    - https://www.codechef.com/practice/course/arrays-intermediate/ARRAYSP04/problems/MERGESORTED
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

# T.C = O(n+m)
# S.C = O(n+m)

arr1 = [1, 1, 1, 2, 4, 6, 7]
arr2 = [1, 2, 3, 6, 7, 8, 9, 10]
def union(arr1, arr2):
    n = len(arr1)
    m = len(arr2)
    i = 0
    j = 0
    result = []
    while i < n and j < m:
        if arr1[i] < arr2[j]:
            result.append(arr1[i])
            i+=1
        else:
            result.append(arr2[j])
            j+=1
    # When only i is remaining
    while i < n:
        result.append(arr1[i])
        i+=1
    # When only j is remaining
    while j < m:
        result.append(arr2[j])
        j+=1
    return result
print(union(arr1, arr2))