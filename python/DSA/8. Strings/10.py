'''
> Date Created: 02/01/2027
> Dates of Update:
> Author: Ishaan Rastogi
> Purpose: To check if 2 strings are anagrams of each other
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''
def isAnagram(s, t):
    if len(s) != len(t):
        return False
    sort_s = sorted(s)
    sort_t = sorted(t)
    if sort_s == sort_t:
        return True
    return False
print(isAnagram("anagram","nagaram"))