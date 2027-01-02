'''
> Date Created: 02/01/2027
> Dates of Update:
> Author: Ishaan Rastogi
> Purpose: To check one string is rotation of another in optimal way
> Problem link:
    - https://leetcode.com/problems/rotate-string/
    - https://takeuforward.org/practice/dsa/rotate-string
    - https://www.geeksforgeeks.org/problems/check-if-strings-are-rotations-of-each-other-or-not-1587115620/1
    - https://www.codechef.com/practice/course/strings-intermediate/STRINGSP02/problems/ROTATESTRING
    - https://www.naukri.com/code360/problems/check-if-one-string-is-a-rotation-of-another-string_1115683
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''
def rotateString(s, goal):
    if len(s) != len(goal):
        return False
    double_s = s + s
    if goal in double_s:
        return True
    return False
print(rotateString("abcde","deabc"))