'''
> Date Created: 14/12/2026
> Dates of Update: 
> Author: Ishaan Rastogi
> Purpose: To rotate matrix by 90 degrees anti-clockwise in optimal way
> Problem link:
    - https://www.geeksforgeeks.org/problems/rotate-by-90-degree-1587115621/1
    - https://www.naukri.com/code360/problems/rotate-matrix-by-90-degrees_981261
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

arr = [[1,2,3,4],[5,6,7,8],[9,10,11,12],[13,14,15,16]]
def rotate(arr):
    n = len(arr)
    # Transpose
    for i in range(n-1):
        for j in range(i+1,n):
            arr[i][j], arr[j][i] = arr[j][i], arr[i][j] # swapping
    arr.reverse() # reverse each col
    return arr
print(rotate(arr))