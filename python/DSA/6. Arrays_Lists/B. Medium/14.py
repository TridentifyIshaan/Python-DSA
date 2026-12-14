'''
> Date Created: 13/12/2026
> Dates of Update: 14/12/2026 
> Author: Ishaan Rastogi
> Purpose: To find length of longest consecutive sequence in optimal way
> Problem Link:
    - https://leetcode.com/problems/longest-consecutive-sequence
    - https://www.geeksforgeeks.org/problems/longest-consecutive-subsequence2449/1
    - https://takeuforward.org/practice/dsa/longest-consecutive-sequence-in-an-array
    - https://www.codechef.com/practice/course/arrays-strings-advanced/ARRAYSP06/problems/CONSECUTIVE
    - https://www.naukri.com/code360/problems/longest-consecutive-sequence_759408
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

arr = [1, 99, 101, 98, 2, 5, 3, 100, 1, 1]
def longestConsecutive(arr):
    n = len(arr)
    S = set()
    for i in range(n):
        S.add(arr[i])
    longest = 0
    for j in S:
        if j-1 not in S:
            x = j
            count = 1
            while x+1 in S:
                count+=1
                x+=1
            longest = max(longest,count)
    return longest
print(longestConsecutive(arr))      