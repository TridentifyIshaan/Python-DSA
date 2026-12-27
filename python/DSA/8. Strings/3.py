'''
> Date Created: 27/12/2026
> Dates of Update:
> Author: Ishaan Rastogi
> Purpose: To reverse letters in a string
> Problem link:
    - https://www.geeksforgeeks.org/problems/reverse-each-word-in-a-given-string1001/1
    - https://leetcode.com/problems/reverse-words-in-a-string-iii/
    - https://neetcode.io/problems/reverse-words-in-a-string-iii/question
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

def reverseWords(s):
    words = s[::-1].split()
    res = []
    for i in range(len(words)-1,-1,-1):
        res.append(words[i])
        if i != 0:
            res.append(" ")
    return "".join(res)
print(reverseWords("the sky is blue"))