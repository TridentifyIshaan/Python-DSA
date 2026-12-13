'''
> Date Created: 12/12/2026
> Dates of Update: 
> Author: Ishaan Rastogi
> Purpose: To find two sum in optimal way (dictionary)
> Problem Link:
    - https://leetcode.com/problems/two-sum
    - https://www.geeksforgeeks.org/problems/key-pair5616/1
    - https://takeuforward.org/practice/dsa/two-sum
    - https://www.codechef.com/practice/course/arrays-intermediate/ARRAYSP04/problems/TWOSUMM
    - https://www.naukri.com/code360/problems/reading_6845742
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

arr = [5, 9, 1, 2, 4, 15, 6, 3]
target = 13
def twoSum(arr, target):
    n = len(arr)
    dict = {}
    for i in range(n):
        remaining = target - arr[i]
        if remaining in dict:
            return [dict[remaining], i]
        dict[arr[i]] = i # Set index as key
print(twoSum(arr,target))