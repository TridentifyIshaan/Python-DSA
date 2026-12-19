'''
> Date Created: 19/12/2026
> Dates of Update:
> Author: Ishaan Rastogi
> Purpose: To find floor and ceil (values not index) of the given element in an unsorted array.
> Problem link:
    - https://www.geeksforgeeks.org/problems/ceil-the-floor2802/1
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

def lowerBound(arr,target):
    n = len(arr)
    floor = ceil = -1
    for num in arr:
        if num <= target and (floor == -1 or num > floor):
            floor = num
        if num >= target and (ceil == -1 or num < ceil):
            ceil = num
    return [floor, ceil]
print(lowerBound([3, 4, 4, 7, 8, 10], 5))