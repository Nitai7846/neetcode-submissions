class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:

        n = len(coins)

        cache = {}

        def dfs(remaining):

            if remaining == 0:
                return 0
            
            if remaining < 0:
                return float('inf') 
            
            if remaining in cache:
                return cache[remaining]

            min_coins = float('inf')

            for coin in coins:

                min_coins = min(min_coins, 1+dfs(remaining-coin))
            
            cache[remaining] = min_coins

            return cache[remaining]
        
        ans = dfs(amount)

        return ans if ans != float('inf') else -1







        