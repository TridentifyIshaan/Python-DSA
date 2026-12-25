'''
> Date Created: 26/12/2026
> Dates of Update:
> Author: Ishaan Rastogi
> Purpose: To remove outermost close paranthesis
> Problem link:
    - https://leetcode.com/problems/remove-outermost-parentheses/
    - https://takeuforward.org/practice/dsa/remove-outermost-parentheses
    - https://www.geeksforgeeks.org/problems/outermost-parentheses/1
    - https://www.codechef.com/practice/course/strings-intermediate/STRINGSP02/problems/REMOVEPAREN
    - https://neetcode.io/problems/remove-outermost-parentheses/question
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

def removeOuterParentheses(s):
    res = ""
    count = 0
    for ch in s:
        if ch == '(':
            count += 1
            if count > 1:
                res += ch
        else:
            count -= 1
            if count > 0:
                res += ch
    return res
print(removeOuterParentheses("(()())(())"))