'''
> Date Created: 07/12/2026
> Dates of Update:
> Author: Ishaan Rastogi
> Purpose: To check if a string is palindrome with alphanumeric and punctuation cases using while loop
> Problem Links:
  - https://leetcode.com/problems/valid-palindrome/
  - https://neetcode.io/problems/is-palindrome/question
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

s = "A man, a plan, a canal: Panama"
def isPalindrome(s: str) -> bool:
    cleaned = "".join(ch.lower() for ch in s if ch.isalnum())    
    def func(l: int, r: int) -> bool:
        while l <= r:
            if cleaned[l] != cleaned[r]:
                return False
            l+=1
            r-=1
        return True
    return func(0, len(cleaned)-1)
print(isPalindrome(s))