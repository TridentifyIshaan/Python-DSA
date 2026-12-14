'''
> Date Created: 14/12/2026
> Dates of Update: 
> Author: Ishaan Rastogi
> Purpose: To rotate matrix by 90 degrees clockwise in optimal way
> Problem link:
    - https://leetcode.com/problems/rotate-image/
    - https://takeuforward.org/practice/dsa/rotate-matrix-by-90-degrees
    - https://www.naukri.com/code360/problems/rotate-clockwise_4607762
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
    # Reverse
    for k in range(n):
        arr[k].reverse() # reverse each row
    return arr
print(rotate(arr))