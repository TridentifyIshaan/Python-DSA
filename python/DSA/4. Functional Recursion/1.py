'''
> Date Created: 20/07/2025
> Dates of Update: 07/12/2026, 02/01/2027
> Author: Ishaan Rastogi
> Purpose: To print factorial of a number using loops
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

def factorial(n):
    factorial = 1
    for i in range(2,n+1):
        factorial *= i
    return factorial
print(factorial(5))