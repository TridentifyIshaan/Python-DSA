'''
> Date Created: 14/12/2026
> Dates of Update: 
> Author: Ishaan Rastogi
> Purpose: To print transpose of 2-D array
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

arr = [[5,20,3],[7,-10,9],[1,-52,6]]
def iterateArray(arr):
    rows = len(arr)
    cols = len(arr[0])
    result = [[0] * rows for _ in range(cols)]
    for i in range(rows):
        for j in range(cols):
            result[j][i] = arr[i][j]
    print(result)
iterateArray(arr)