'''
> Date Created: 02/01/2027
> Dates of Update:
> Author: Ishaan Rastogi
> Purpose: To check if 2 strings are anagrams of each other in optimal way
> Problem link:
    - https://leetcode.com/problems/valid-anagram/
    - https://www.geeksforgeeks.org/problems/anagram-1587115620/1
    - https://takeuforward.org/practice/dsa/valid-anagram
    - https://www.codechef.com/practice/course/strings/STRINGS/problems/VALIDANAGRAM
    - https://www.naukri.com/code360/problems/anagram-pairs_626517
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''
def isAnagram(s, t):
    if len(s) != len(t):
        return False
    dict = {}
    for ch in s:
        dict[ch] = dict.get(ch,0) + 1
    for ch in t:
        if ch not in dict:
            return False
        else:
            if dict[ch] == 0:
                return False
            else:
                dict[ch] -= 1
    return True
print(isAnagram("anagram","nagaram"))