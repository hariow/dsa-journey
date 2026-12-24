## Best Time to Buy and Sell Stock IV


## Recursion
## T.C. O(2^N)
## S.C. O(N)

class Solution:
    def solve(self, index, buy, limit, prices):
        if index == len(prices):
            return 0
        if limit == 0:
            return 0
        if buy == 1:
            buy_p = -prices[index] + self.solve(index + 1, 0, limit, prices)
            not_buy = 0 + self.solve(index + 1, 1, limit, prices)
            profit = max(buy_p, not_buy)
        else:
            sell = prices[index] + self.solve(index + 1, 1, limit - 1, prices)
            not_sell = 0 + self.solve(index + 1, 0, limit, prices)
            profit = max(sell, not_sell)
        return profit

    def maxProfit(self, k: int, prices: List[int]) -> int:
        return self.solve(0, 1, k, prices)
    

## Memoization
## T.C. O(N*K)
## S.C. O(N*K) + O(N) = O(N*K)

class Solution:
    def solve(self, index, buy, limit, prices, dp):
        if index == len(prices):
            return 0
        if limit == 0:
            return 0
        if dp[index][buy][limit] != -1:
            return dp[index][buy][limit]
        if buy == 1:
            buy_p = -prices[index] + self.solve(index + 1, 0, limit, prices, dp)
            not_buy = 0 + self.solve(index + 1, 1, limit, prices, dp)
            profit = max(buy_p, not_buy)
        else:
            sell = prices[index] + self.solve(index + 1, 1, limit - 1, prices, dp)
            not_sell = 0 + self.solve(index + 1, 0, limit, prices, dp)
            profit = max(sell, not_sell)
        dp[index][buy][limit] = profit
        return dp[index][buy][limit]

    def maxProfit(self, k: int, prices: List[int]) -> int:
        n = len(prices)
        dp = [[[-1 for _ in range(k + 1)] for _ in range(2)] for _ in range(n)]
        return self.solve(0, 1, k, prices, dp)


## Tabulation
## T.C. O(N*K)
## S.C. O(N*K)

class Solution:
    def maxProfit(self, k: int, prices: List[int]) -> int:
        n = len(prices)
        dp = [[[-1 for _ in range(k + 1)] for _ in range(2)] for _ in range(n + 1)]

        # Base Conditions
        for buy in range(0, 2):
            for limit in range(0, k + 1):
                dp[n][buy][limit] = 0

        for index in range(0, n + 1):
            for buy in range(0, 2):
                dp[index][buy][0] = 0

        for index in range(n - 1, -1, -1):
            for buy in range(0, 2):
                for limit in range(1, k + 1):
                    if buy == 1:
                        buy_p = -prices[index] + dp[index + 1][0][limit]
                        not_buy = 0 + dp[index + 1][1][limit]
                        profit = max(buy_p, not_buy)
                    else:
                        sell = prices[index] + dp[index + 1][1][limit - 1]
                        not_sell = 0 + dp[index + 1][0][limit]
                        profit = max(sell, not_sell)

                    dp[index][buy][limit] = profit

        return dp[0][1][k]


## Tabulation with Space Optimization
## T.C. O(N*K)
## S.C. O(K)

class Solution:
    def maxProfit(self, k: int, prices: List[int]) -> int:
        n = len(prices)
        ahead = [[-1 for _ in range(k + 1)] for _ in range(2)]

        # Base: after the last day, profit is 0 for all states
        for buy in range(0, 2):
            for limit in range(0, k + 1):
                ahead[buy][limit] = 0

        # limit 0 is always 0 profit
        for buy in range(0, 2):
            ahead[buy][0] = 0

        for index in range(n - 1, -1, -1):
            curr = [[-1 for _ in range(k + 1)] for _ in range(2)]

            for buy in range(0, 2):
                for limit in range(0, k + 1):
                    if limit == 0:
                        profit = 0
                    elif buy == 1:
                        buy_p = -prices[index] + ahead[0][limit]
                        not_buy = 0 + ahead[1][limit]
                        profit = max(buy_p, not_buy)
                    else:
                        sell = prices[index] + ahead[1][limit - 1]
                        not_sell = 0 + ahead[0][limit]
                        profit = max(sell, not_sell)

                    curr[buy][limit] = profit

            ahead = curr

        return ahead[1][k]