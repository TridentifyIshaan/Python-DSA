'''
> Date Created: 11/12/2026
> Dates of Update: 
> Author: Ishaan Rastogi
> Purpose: To merge 2 sorted arrays without duplicates
> Problem Link:
    - https://www.geeksforgeeks.org/problems/union-of-two-sorted-arrays-1587115621/1
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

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
            if len(result) == 0 or result[-1] != arr1[i]:
                result.append(arr1[i])
            i+=1
        else:
            if len(result) == 0 or result[-1] != arr2[j]:
                result.append(arr2[j])
            j+=1
    # When only i is remaining
    while i < n:
        if len(result) == 0 or result[-1] != arr1[i]:
            result.append(arr1[i])
        i+=1
    # When only j is remaining
    while j < m:
        if len(result) == 0 or result[-1] != arr2[j]:
            result.append(arr2[j])
        j+=1
    return result
print(union(arr1, arr2))