'''
> Date Created: 27/12/2026
> Dates of Update:
> Author: Ishaan Rastogi
> Purpose: To reverse words in a string
> Problem link:
    - https://leetcode.com/problems/reverse-words-in-a-string/
    - https://www.geeksforgeeks.org/problems/reverse-words-in-a-given-string5459/1 [Slight variation]
    - https://takeuforward.org/practice/dsa/reverse-words-in-a-given-string
    - https://www.codechef.com/practice/course/strings/STRINGS/problems/PALINDRCHECK
    - https://www.naukri.com/code360/problems/reverse-words_696444
    - https://neetcode.io/problems/reverse-words-in-a-string/question
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

def reverseWords(s):
    words = s.split()
    res = []
    for i in range(len(words)-1,-1,-1):
        res.append(words[i])
        if i != 0:
            res.append(" ")
    return "".join(res)
print(reverseWords("the sky is blue"))