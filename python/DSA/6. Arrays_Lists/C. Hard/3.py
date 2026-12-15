'''
> Date Created: 15/12/2026
> Dates of Update: 
> Author: Ishaan Rastogi
> Purpose: To perform 3Sum in optimal way
> Problem link:
    - https://leetcode.com/problems/3sum/
    - https://www.geeksforgeeks.org/problems/three-sum/1
    - https://takeuforward.org/practice/dsa/3-sum
    - https://www.naukri.com/code360/problems/three-sum_6922132
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

def threeSum(arr):
    n = len(arr)
    ans = []
    arr.sort()
    for i in range(n):
        if i != 0 and arr[i] == arr[i - 1]:
            continue
        j = i+1
        k = n-1
        while j < k:
            sum = arr[i] + arr[j] + arr[k]
            if sum < 0:
                j += 1
            elif sum > 0:
                k -= 1
            else:
                ans.append([arr[i], arr[j], arr[k]])
                j += 1
                k -= 1
                while j < k and arr[j] == arr[j - 1]:
                    j += 1
                while j < k and arr[k] == arr[k + 1]:
                    k -= 1
    return ans    
print(threeSum([-1, 0, 1, 2, -1, 4]))