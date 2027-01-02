'''
> Date Created: 07/12/2026
> Dates of Update:
> Author: Ishaan Rastogi
> Purpose: To check if a string is palindrome or not using while loop
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

s = "NITIN"

def palindrome(s, l, r):
    while l <= r:
        if s[l] != s[r]:
            return False
        l+=1
        r-=1
    return True
print(palindrome(s, 0, len(s)-1))