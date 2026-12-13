'''
> Date Created: 13/12/2026
> Dates of Update: 
> Author: Ishaan Rastogi
> Purpose: To find maximum sum subarray including all integers
> Problem Link:
    - https://www.codechef.com/practice/course/arrays-strings-advanced/ARRAYSP06/problems/PRINTSUBARAY
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

arr = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
def maxSubarray(arr):
    best = [] # stores highest sum
    best_sum = float("-inf")	
    curr = [] # collects numbers
    curr_sum = 0
    for i in arr:
        curr.append(i)
        curr_sum += i
        # when sum is equal, we pick longer array; if same length, then keep older
        if curr_sum > best_sum or (curr_sum == best_sum and len(curr) > len(best)):
            best_sum = curr_sum
            best = curr[:] # to avoid aliasing
        if curr_sum < 0:
            curr = [] # empty on negative
            curr_sum = 0
    return best
print(maxSubarray(arr))