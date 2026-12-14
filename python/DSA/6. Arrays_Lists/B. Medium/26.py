'''
> Date Created: 14/12/2026
> Dates of Update: 
> Author: Ishaan Rastogi
> Purpose: To print matrix in spiral order
> Problem link:
    - https://leetcode.com/problems/spiral-matrix/
    - https://www.geeksforgeeks.org/problems/spirally-traversing-a-matrix-1587115621/1
    - https://www.naukri.com/code360/problems/spiral-matrix_6922069
    - https://www.hackerearth.com/problem/algorithm/spiral-matrix-1/
    
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

matrix = [[1,2,3,4,5,6],[20,21,22,23,24,7],[19,32,33,34,25,8],[18,31,36,35,26,9],[17,30,29,28,27,10],[16,15,14,13,12,11]]
def spiral(matrix):
    if not matrix or not matrix[0]:
        return []
    
    result = []
    top, left = 0, 0
    bottom, right = len(matrix) - 1, len(matrix[0]) - 1
    
    while top <= bottom and left <= right:
        for i in range(left, right+1):
            result.append(matrix[top][i])
        top+=1
        for i in range(top, bottom+1):
            result.append(matrix[i][right])
        right-=1
        if top <= bottom: # to save from printing the previous rows
            for i in range(right, left-1,-1):
                result.append(matrix[bottom][i])
            bottom-=1
        if left <= right: # to save from printing the previous columns
            for i in range(bottom, top-1,-1):
                result.append(matrix[i][left])
            left+=1
    return result
print(spiral(matrix))