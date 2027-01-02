'''
> Date Created: 15/09/2026
> Dates of Update: 07/12/2026, 02/01/2027
> Author: Ishaan Rastogi
> Purpose: To find factorial of a number using recursion
> Problem link:
    - https://www.geeksforgeeks.org/problems/factorial5739/1 
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

def fact(N):
    if N == 0 or N == 1:
        return 1
    return N * fact(N-1)
print(fact(5))