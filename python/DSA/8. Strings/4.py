'''
> Date Created: 27/12/2026
> Dates of Update:
> Author: Ishaan Rastogi
> Purpose: To find largest odd number in a string
> Problem link:
    - https://leetcode.com/problems/largest-odd-number-in-string/
    - https://takeuforward.org/practice/dsa/largest-odd-number-in-a-string [Slight variation]
    - https://www.geeksforgeeks.org/problems/largest-odd-number-in-string/1
    - https://www.codechef.com/practice/course/strings/STRINGS/problems/LARGODDSTRIN
    - https://neetcode.io/problems/largest-odd-number-in-string/question
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

def largestOddNumber(num):
    n = len(num)
    for i in range(n-1,-1,-1):
        if int(num[i])%2 == 1: # remainder 1 when dividing by 2 -> odd
            return num[0:i+1]
    return ""
print(largestOddNumber("6783842"))