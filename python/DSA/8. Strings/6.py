'''
> Date Created: 28/12/2026
> Dates of Update:
> Author: Ishaan Rastogi
> Purpose: To find Longest Common Prefix
> Problem link:
    - https://leetcode.com/problems/longest-common-prefix/
    - https://www.geeksforgeeks.org/problems/longest-common-prefix-in-an-array5129/1
    - https://takeuforward.org/practice/dsa/longest-common-prefix
    - https://www.codechef.com/practice/course/strings-intermediate/STRINGSP02/problems/LONGESPREFIX
    - https://www.naukri.com/code360/problems/longest-common-prefix_2090383
    - https://neetcode.io/problems/longest-common-prefix/question
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

def longestCommonPrefix(strs):
    if len(strs) == 0:
        return ""
    result = ""
    base = strs[0]
    for i in range(len(base)):
        for word in strs[1:]:
            if i == len(word) or word[i] != base[i]:
                return result
        result += base[i]
    return result
print(longestCommonPrefix(["flower","flow","flight"]))