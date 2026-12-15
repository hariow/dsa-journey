##  0/1 Knapsack 



## 0/1 Knapsack


## Recursion  T.C. O(2^N)  S.C. O(N)

class Solution:
    def knapsack(self, W: int, val: list[int], wt: list[int]) -> int:

        def func(index, w):

            if index == 0:
                if wt[index] <= w:
                    return val[index]
                return 0

            if wt[index] > w:
                pick = float("-inf")
            else:
                pick = val[index] + func(index - 1, w - wt[index])

            not_pick = func(index - 1, w)

            return max(pick, not_pick)

        return func(len(wt) - 1, W)


## Memorization T.C. O(N*W)  S.C. O(N*W) + O(N)

class Solution:
    def solve(self, index, W, val, wt, dp):
        # Base: first item
        if index == 0:
            if wt[index] <= W:
                return val[index]
            return 0

        # Cached result
        if dp[index][W] != -1:
            return dp[index][W]

        # Decision: pick if it fits, else -inf
        if wt[index] > W:
            pick = float("-inf")
        else:
            pick = val[index] + self.solve(index - 1, W - wt[index], val, wt, dp)

        not_pick = 0 + self.solve(index - 1, W, val, wt, dp)

        dp[index][W] = max(pick, not_pick)
        return dp[index][W]

    def knapsack(self, W, val, wt):
        n = len(wt)
        dp = [[-1 for _ in range(0, W + 1)] for _ in range(n)]
        return self.solve(n - 1, W, val, wt, dp)


## Tabulation T.C. O(N*W) S.C. O(N*W)

class Solution:
    def knapsack(self, W, val, wt):
        n = len(wt)

        # dp[i][w] -> max value using items up to i with capacity w
        dp = [[0 for _ in range(0, W + 1)] for _ in range(n)]

        # Initialize first item row
        for w in range(0, W + 1):
            if wt[0] <= w:
                dp[0][w] = val[0]

        # Fill table
        for index in range(1, n):
            for W_ in range(0, W + 1):
                if wt[index] > W_:
                    pick = float("-inf")
                else:
                    pick = val[index] + dp[index - 1][W_ - wt[index]]

                not_pick = 0 + dp[index - 1][W_]
                dp[index][W_] = max(pick, not_pick)

        return dp[n - 1][W]


## Tabulation with space optimization using 2 one-dimensional arrays

## T.C. O(N*W)  S.C. O(W)

class Solution:
    def knapsack(self, W, val, wt):
        n = len(wt)
        prev = [0 for _ in range(0, W + 1)]

        # Initialize first item row
        for w in range(0, W + 1):
            if wt[0] <= w:
                prev[w] = val[0]

        # Build next rows
        for index in range(1, n):
            curr = [0 for _ in range(0, W + 1)]

            for W_ in range(0, W + 1):
                if wt[index] > W_:
                    pick = float("-inf")
                else:
                    pick = val[index] + prev[W_ - wt[index]]

                not_pick = 0 + prev[W_]
                curr[W_] = max(pick, not_pick)

            prev = curr

        return prev[W]


## Tabulation Space Optimization using a Single 1D Array

## T.C. O(N*W)  S.C. O(W)

class Solution:
    def knapsack(self, W, val, wt):
        n = len(wt)
        prev = [0] * (W + 1)

        # Initialize first item
        for w in range(wt[0], W + 1):
            prev[w] = val[0]

        # Single-array optimization
        for index in range(1, n):
            for w in range(W, wt[index] - 1, -1):

                pick = val[index] + prev[w - wt[index]]
                not_pick = prev[w]

                prev[w] = max(pick, not_pick)

        return prev[W]
