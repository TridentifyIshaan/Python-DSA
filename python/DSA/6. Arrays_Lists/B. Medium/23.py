'''
> Date Created: 14/12/2026
> Dates of Update: 
> Author: Ishaan Rastogi
> Purpose: To rotate matrix by 90 degrees clockwise
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

arr = [[1,2,3,4],[5,6,7,8],[9,10,11,12],[13,14,15,16]]
def rotate(arr):
    n = len(arr)
    result = [[0 for _ in range(n)] for _ in range(n)] # list comprehension - 2D arr of 0
    for i in range(n):
        for j in range(n):
            result[j][n-1-i] = arr[i][j]
    return result
print(rotate(arr))