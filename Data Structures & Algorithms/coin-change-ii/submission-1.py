class Solution:
    def change(self, amount: int, coins: List[int]) -> int:

        n = len(coins)
        cache = {}
       


        def dfs(remaining, i):

            count = 0

            if remaining == 0:
                return 1 
            
            if remaining < 0:
                return 0 
            
            if (remaining,i) in cache:
                return cache[remaining,i]
            
            if i == n:
                return count
            
            for j in range(i,n):

                count += dfs(remaining - coins[j], j)
                cache[remaining,i] = count

            return cache[remaining,i]

        return dfs(amount,0)

        