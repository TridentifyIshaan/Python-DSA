'''
> Date Created: 15/09/2026
> Dates of Update: 07/12/2026
> Author: Ishaan Rastogi
> Purpose: To reverse a list/array using recursion
> Problem Links:
  - https://www.geeksforgeeks.org/problems/reverse-an-array/1
  - https://takeuforward.org/practice/dsa/reverse-an-array-beginner
  - https://www.hackerrank.com/challenges/arrays-ds/problem
  - https://www.naukri.com/code360/problems/reverse-the-array_1262298
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

num = [5,7,3,2,6,1,5,9]
l = 0
r = len(num) - 1

def func(num, l, r): # array, left pointer, right pointer
    if l >= r:
        return
    num[l], num[r] = num[r], num[l] # swap the elements
    func(num, l+1, r-1) # recurse for the remaining elements

def reverseArr(num, l, r):
    func(num, l, r) # calling the function into an another function
    return num
print(reverseArr(num, 2, 5))
print(reverseArr(num, l, r))