'''
> Date Created: 14/12/2026
> Dates of Update: 
> Author: Ishaan Rastogi
> Purpose: To set columns and rows of a Matrix element carrying 0, zero in optimal way
> Problem link:
    - https://leetcode.com/problems/set-matrix-zeroes
    - https://www.geeksforgeeks.org/problems/set-matrix-zeroes/1
    - https://takeuforward.org/practice/dsa/set-matrix-zeroes
    - https://www.naukri.com/code360/problems/set-matrix-zeros_3846774
    - https://neetcode.io/problems/set-zeroes-in-matrix
    - 
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

arr = [[7,10,29,3],[1,20,0,4],[19,0,6,11],[4,27,14,7]]
def setZeros(arr):
    r = len(arr)
    c = len(arr[0])
    # list comprehensions
    rowtrack = [ 0 for _ in range(r)]
    coltrack = [ 0 for _ in range(c)]
    for i in range(r):
        for j in range(c):
            if arr[i][j] == 0:
                rowtrack[i] = -1
                coltrack[j] = -1
    for i in range(r):
        for j in range(c):
            if rowtrack[i] == -1 or coltrack[j] == -1:
                arr[i][j] = 0
    return arr
print(setZeros(arr))