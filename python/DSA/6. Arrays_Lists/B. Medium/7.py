'''
> Date Created: 13/12/2026
> Dates of Update: 
> Author: Ishaan Rastogi
> Purpose: To find best profit by buying & selling Stock
> Operating System: This is only for Windows & Mac OS, it may or may not work on other OS
> Program Status: 100% Working
'''

prices = [7, 2, 1, 5, 6, 4, 8]
def maxP(prices):
    n = len(prices)
    max_p = 0
    p = 0
    for i in range(n):
        for j in range(i+1,n):
            if prices[j] > prices[i]:
                p = prices[j] - prices[i]
                max_p = max(max_p,p)
    return max_p
print(maxP(prices))