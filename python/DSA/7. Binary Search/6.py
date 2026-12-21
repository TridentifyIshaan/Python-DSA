'''
> Date Created: 19/12/2026
> Dates of Update: 21/12/2026
> Author: Ishaan Rastogi
> Purpose: To find floor of the given element.
> Problem link:
    - https://www.geeksforgeeks.org/problems/floor-in-a-sorted-array-1587115620/1
    - https://www.naukri.com/code360/problems/find-floor-value_920447 [FLOOR VALUE]
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

def findFloor(arr,target):
    n = len(arr)
    floor = -1 # change lb to floor and n to -1
    l = 0
    r = n-1
    while l <= r:
        mid = (l+r)//2
        if arr[mid] <= target: # change to <=
            floor = mid
            l = mid+1 # do l = mid+1 here
        else:
            r = mid-1 # do r = mid-1 here
    return floor
print(findFloor([1,1,1,2,3,3,5,6,7,7,7,9,12,12,13], 1))