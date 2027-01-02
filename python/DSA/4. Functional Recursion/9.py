'''
> Date Created: 07/12/2026
> Dates of Update:
> Author: Ishaan Rastogi
> Purpose: To find the fibonacci number
> Problem Links:
  - https://leetcode.com/problems/fibonacci-number/
  - https://www.geeksforgeeks.org/problems/nth-fibonacci-number1335/1
  - https://takeuforward.org/practice/dsa/fibonacci-number-i
  - https://takeuforward.org/practice/dsa/fibonacci-number
  - https://www.codechef.com/practice/course/dynamic-programming/INTDP01/problems/DPFIBONACCI
  - https://www.hackerearth.com/problem/algorithm/fibonacci-seris/
  - https://www.hackerrank.com/challenges/ctci-fibonacci-numbers/problem
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

def fib(n: int) -> int:
    def func(n):
        if n == 0 or n == 1:
            return n
        return func(n-1) + func(n-2)
    return func(n)
print(fib(9))