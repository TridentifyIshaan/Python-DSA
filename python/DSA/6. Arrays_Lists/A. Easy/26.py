'''
> Date Created: 11/12/2026
> Dates of Update: 19/12/2026
> Author: Ishaan Rastogi
> Purpose: To merge 2 sorted arrays without using any extra space (in-place split into a and b)
> Problem Link:
    - https://www.geeksforgeeks.org/problems/merge-two-sorted-arrays-1587115620/1
    - https://www.naukri.com/code360/problems/merge-two-sorted-arrays-without-extra-space_6898839
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

# T.C = O(min(n, m) + (n log n + m log m))
# S.C = O(1)

a = [1, 1, 1, 2, 4, 6, 7]
b = [1, 2, 3, 6, 7, 8, 9, 10] 

def mergeArrays(a, b):
    n = len(a)
    m = len(b)
    #backward
    l = n - 1 #left
    r = 0 # right

    # backward merge
    while l >= 0 and r < m:
        if a[l] > b[r]:
            a[l], b[r] = b[r], a[l]
            l -= 1
            r += 1
        else:
            break
    a.sort()
    b.sort()
    return a, b
print(mergeArrays(a, b))