'''
> Date Created: 14/12/2026
> Dates of Update: 
> Author: Ishaan Rastogi
> Purpose: To set columns and rows of a Matrix element carrying 0, zero.
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

arr = [[7,9,2,3],[20,8,0,10],[29,0,-10,5],[4,14,6,7]]
def markInfinity(arr,row,col):
    r = len(arr)
    c = len(arr[0])
    for i in range(r):
        if arr[i][col] != 0:
            arr[i][col] = float("inf")
    for j in range(c):
        if arr[row][j] != 0:
            arr[row][j] = float("inf")
def setZeros(arr):
    r = len(arr)
    c = len(arr[0])
    for i in range(r):
        for j in range(c):
            if arr[i][j] == 0:
                markInfinity(arr,i,j)
    for i in range(r):
        for j in range(c):
            if arr[i][j] == float("inf"):
                arr[i][j] = 0
    return arr
print(setZeros(arr))