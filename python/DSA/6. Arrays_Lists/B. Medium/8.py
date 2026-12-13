'''
> Date Created: 13/12/2026
> Dates of Update: 
> Author: Ishaan Rastogi
> Purpose: To find best profit by buying & selling Stock in optimal way
> Problem Link:
    - https://leetcode.com/problems/best-time-to-buy-and-sell-stock/
    - https://takeuforward.org/practice/dsa/best-time-to-buy-and-sell-stock
    - https://www.naukri.com/code360/problems/stocks-are-profitable_893405
    - https://neetcode.io/problems/buy-and-sell-crypto
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

prices = [7, 2, 1, 5, 6, 4, 8]
def maxP(prices):
    n = len(prices)
    max_profit = 0
    min_price = float("inf")
    for i in range(n):
        min_price = min(min_price, prices[i])
        max_profit = max(max_profit, prices[i] - min_price)
    return max_profit
print(maxP(prices))