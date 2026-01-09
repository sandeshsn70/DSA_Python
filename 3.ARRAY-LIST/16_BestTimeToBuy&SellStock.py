## Leetcode - 121

## Bruteforce solution

def func(prices):
    max_profit = 0
    min_prices = float("inf")
    n = len(prices)
    for i in range(0,n):
        min_prices = min(min_prices,prices[i])
        max_profit = max(max_profit,prices[i]-min_prices)
    return max_profit

prices = [7,1,5,3,6,4]
print(func(prices))

## optimal Solution

def maxProfit(prices):
    n = len(prices)
    maximum = 0
    for i in range(n):
        for j in range(i+1, n):
            if prices[j] > prices[i]:
                maximum = max(maximum, prices[j] - prices[i])
    return maximum

prices = [7,1,5,3,6,4]
print(maxProfit(prices))