'''
> Date Created: 20/07/2025
> Dates of Update: 07/12/2026, 02/01/2027
> Author: Ishaan Rastogi
> Purpose: To check whether a number is prime or not
> Problem link:
    - https://www.geeksforgeeks.org/problems/prime-number2314/1
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

def isPrime(n):
    if n <= 1:
        return False
    for i in range(2, n):
        if (n % i) == 0:
            return False
            break
    else:
        return True
print(isPrime(23))