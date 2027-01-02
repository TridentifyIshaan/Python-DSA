'''
> Date Created: 02/01/2027
> Dates of Update:
> Author: Ishaan Rastogi
> Purpose: To check one string is rotation of another
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''
def rotateString(s, goal):
    if len(s) != len(goal):
        return False
    curr_s = s
    n = len(curr_s)
    for i in range(n):
        if curr_s == goal:
            return True
        curr_s = curr_s[-1] + curr_s[:-1]
    return False
print(rotateString("abcde","deabc"))