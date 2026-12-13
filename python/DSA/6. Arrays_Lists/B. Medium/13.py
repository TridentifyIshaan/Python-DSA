'''
> Date Created: 13/12/2026
> Dates of Update: 
> Author: Ishaan Rastogi
> Purpose: To find length of longest consecutive sequence in better way
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

arr = [1, 99, 101, 98, 2, 5, 3, 100, 1, 1]
def longestConsecutive(arr):
    n = len(arr)
    arr.sort()
    count = longest = 0
    last_smaller = float("-inf")
    for i in range(n):
        j = arr[i]
        if j-1 == last_smaller:
            count += 1
            last_smaller = j
        elif j-1 != last_smaller:
            count=1
            last_smaller = j
        longest = max(longest,count)
    return longest
print(longestConsecutive(arr))      