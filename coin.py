def mincoins(coins, target):
    dp = [float('inf')] * (target + 1)
    dp[0] = 0
    
    for coin in coins:
        for val in range(coin, target + 1):
            dp[val] = min(dp[val], dp[val - coin] + 1)
            
    return dp[target]

coins = [2, 5, 8]
target = 21
min_coins = mincoins(coins, target)
print("Minimum number of coins needed: ", min_coins)