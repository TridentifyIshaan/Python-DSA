'''
> Date Created: 13/12/2026
> Dates of Update: 
> Author: Ishaan Rastogi
> Purpose: To rearrange elements by sign when number of +ve & -ve numbers are unequal
> Problem Link:
    - https://www.geeksforgeeks.org/problems/array-of-alternate-ve-and-ve-nos1401/1
    - https://www.naukri.com/code360/problems/rearrange-alternatively_873851
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

arr = [5, 10, -3, -1, -10, 6]
def rearrange(arr):
    pos = [x for x in arr if x >= 0]
    neg = [x for x in arr if x < 0]
    
    n = min(len(pos),len(neg))
    for i in range(n):
        arr[2*i] = pos[i]
        arr[2*i + 1] = neg[i]

    k = 2*n # to add remaining elements
    # Fill leftover +ve
    for i in range(n, len(pos)):
        arr[k] = pos[i]
        k+=1
    # Fill leftover -ve
    for j in range(n, len(neg)):
        arr[k] = neg[j]
        k+=1
    return arr
print(rearrange(arr))