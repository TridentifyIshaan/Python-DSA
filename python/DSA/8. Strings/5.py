'''
> Date Created: 27/12/2026
> Dates of Update:
> Author: Ishaan Rastogi
> Purpose: To find largest even number in a string
> Problem link:
    - https://leetcode.com/problems/largest-even-number/
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

def largestOddNumber(num):
    n = len(num)
    for i in range(n-1,-1,-1):
        if int(num[i])%2 == 0: # remainder 0 when dividing by 2 -> even
            return num[0:i+1]
    return ""
print(largestOddNumber("6783842"))