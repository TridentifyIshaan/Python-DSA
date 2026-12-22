'''
> Date Created: 22/12/2026
> Dates of Update:
> Author: Ishaan Rastogi
> Purpose: To search in a rotated sorted array  without duplicates
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

def search(arr,target):
    n = len(arr)
    for i in range(n):
        if arr[i] == target:
            return i
    return -1
print(search([11,15,20,1,4,5,6,8,9,10],9))