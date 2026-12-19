'''
> Date Created: 11/12/2026
> Dates of Update: 19/12/2026
> Author: Ishaan Rastogi
> Purpose: To find maximum consecutive ones
> Problem Link:
    - https://leetcode.com/problems/max-consecutive-ones
    - https://takeuforward.org/practice/dsa/maximum-consecutive-ones
    - https://www.geeksforgeeks.org/problems/max-consecutive-one/1
    - https://www.naukri.com/code360/problems/maximum-consecutive-ones_3843993
    - https://www.codechef.com/practice/course/arrays-new/ARRAYSP01/problems/MAXCONSECU
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

arr = [1, 1, 0, 1, 0, 1, 1, 1, 1, 0, 1, 1]

def maxOne(arr):
    n = len(arr)
    count = 0
    max_count = 0
    for i in range (n):
        if arr[i] == 1:
            count += 1
        else:
            max_count = max(count, max_count)
            count = 0
    return max(max_count, count)
print(maxOne(arr))