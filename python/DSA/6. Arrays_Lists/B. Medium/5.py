'''
> Date Created: 13/12/2026
> Dates of Update: 
> Author: Ishaan Rastogi
> Purpose: To find maximum sum subarray ignoring negative integers
> Problem Link:
    - https://www.geeksforgeeks.org/problems/maximum-sub-array5443/1
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

arr = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
def maxSubarray(arr):
    best = [] # stores highest sum
    best_sum = -1 # since 0 is also non-negative, we can't take 0	
    curr = [] # collects non-negative numbers
    curr_sum = 0
    for i in arr:
        if i >= 0:
            curr.append(i)
            curr_sum += i
            # when sum is equal, we pick longer array; if same length, then keep older
            if curr_sum > best_sum or (curr_sum == best_sum and len(curr) > len(best)):
                best_sum = curr_sum
                best = curr
        else:
            curr = [] # empty on negative
            curr_sum = 0
    return best if best else [-1] 
print(maxSubarray(arr))