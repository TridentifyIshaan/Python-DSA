'''
> Date Created: 28/12/2026
> Dates of Update:
> Author: Ishaan Rastogi
> Purpose: To find Isomorphic Strings
> Problem link:
    - https://leetcode.com/problems/isomorphic-strings/description/
    - https://www.geeksforgeeks.org/problems/isomorphic-strings-1587115620/1
    - https://takeuforward.org/practice/dsa/isomorphic-string
    - https://www.codechef.com/practice/course/arrays-strings-advanced/STRINGSP06/problems/ISOMORPHICST
    - https://www.naukri.com/code360/problems/isomorphic-strings-_1117636 [Slight variation]
    - https://neetcode.io/problems/isomorphic-strings/question
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

def isIsomorphic(s, t):
    map_st = {}
    map_ts = {}
    for i in range(len(s)):
        char_s = s[i]
        char_t = t[i]
        if char_s in map_st:
            if map_st[char_s] != char_t:
                return False
        else:
            map_st[char_s] = char_t
        if char_t in map_ts:
            if map_ts[char_t] != char_s:
                return False
        else:
            map_ts[char_t] = char_s
    return True
print(isIsomorphic("badc","baba"))