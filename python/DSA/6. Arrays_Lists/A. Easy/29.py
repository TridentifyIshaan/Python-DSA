'''
> Date Created: 11/12/2026
> Dates of Update: 19/12/2026
> Author: Ishaan Rastogi
> Purpose: To find missing number in array in optimal way
> Problem Link:
    - https://leetcode.com/problems/missing-number/
    - https://www.geeksforgeeks.org/problems/missing-number-in-array1416/1
    - https://takeuforward.org/practice/dsa/find-missing-number
    - https://www.naukri.com/code360/problems/missing-number_6680467 
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

arr = [9, 6, 4, 2, 3, 5, 7, 0, 1]

def findMissing(arr):
    n = len(arr)
    sum = 0
    for i in range (n):
        sum += arr[i]
    return (int(n*(n+1)//2) - sum)
print(findMissing(arr))