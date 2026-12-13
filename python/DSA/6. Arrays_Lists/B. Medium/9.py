'''
> Date Created: 13/12/2026
> Dates of Update: 
> Author: Ishaan Rastogi
> Purpose: To rearrange elements by sign when number of +ve & -ve numbers are equal
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

arr = [5, 10, -3, -1, -10, 6]
def rearrange(arr):
    n = len(arr)
    # list comprehensions
    pos = [i for i in arr if i >=0]
    neg = [i for i in arr if i < 0]
    for i in range (n//2): # Half length because we have divided array into half
        arr[2*i] = pos[i]
        arr[2*i + 1] = neg[i]
    return arr
print(rearrange(arr))