'''
> Date Created: 01/08/2026
> Dates of Update: 13/09/2026, 07/12/2026, 02/01/2027
> Author: Ishaan Rastogi
> Purpose: To check if a number is palindrome or not.
> Problem Links:
    - https://www.geeksforgeeks.org/problems/palindrome0746/1
    - https://leetcode.com/problems/palindrome-number/
    - https://takeuforward.org/practice/dsa/palindrome-number
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

# Number palindrome
def isPalindrome(x, result=0):
    num = x # saving so that we can keep the original value also along with the reversed number
    while (num>0):
        id = num%10 # last digit
        result = result * 10 + id # appending last digit first
        num = num//10 # removing last digit
    return result==x
print(isPalindrome(12321))