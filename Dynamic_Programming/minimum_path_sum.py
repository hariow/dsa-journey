## Minimum Path Sum


## Recursion  T.C. O(2^M+N)  S.C. O(M+N)

class Solution:
    def minPathSum(self, grid: list[list[int]]) -> int:
        m = len(grid)
        n = len(grid[0])

        def func(i, j):
            if i == 0 and j == 0:
                return grid[0][0]

            if i < 0 or j < 0:
                return float("inf")

            up = float("inf")
            left = float("inf")

            if i > 0:
                up = func(i-1, j)

            if j > 0:
                left = func(i, j-1)

            return grid[i][j] + min(up, left)

        return func(m-1, n-1)
    

## Memorization   T.C. O(M*N)  S.C. O(M*N) + O(M+N)

class Solution:
    def minPathSum(self, grid: list[list[int]]) -> int:
        m = len(grid)
        n = len(grid[0])
        dp = [[-1 for _ in range(n)]for _ in range(m)]

        def func(i, j,dp):
            if i == 0 and j == 0:
                return grid[0][0]

            if i < 0 or j < 0:
                return float("inf")
            
            if dp[i][j] != -1:
                return dp[i][j]

            up = float("inf")
            left = float("inf")

            if i > 0:
                up = func(i-1, j,dp)

            if j > 0:
                left = func(i, j-1,dp)

            dp[i][j] = grid[i][j] + min(up, left)
            return dp[i][j]

        return func(m-1, n-1,dp)
    

## Tabulation  T.C. O(M*N)  S.C. O(M*N)

class Solution:
    def minPathSum(self, grid: list[list[int]]) -> int:
        m = len(grid)
        n = len(grid[0])

        dp = [[-1 for _ in range(n)] for _ in range(m)]

        dp[0][0] = grid[0][0]

        for i in range(m):
            for j in range(n):
                if i == 0 and j == 0:
                    continue

                if i == 0:
                    up = float("inf")
                else:
                    up = dp[i-1][j]

                if j == 0:
                    left = float("inf")
                else:
                    left = dp[i][j-1]

                dp[i][j] = grid[i][j] + min(up, left)

        return dp[m-1][n-1]


## Tabulation with space optimization   T.C. O(M*N)  S.C. O(N)

class Solution:
    def minPathSum(self, grid: list[list[int]]) -> int:
        m = len(grid)
        n = len(grid[0])

        prev = [0] * n

        for i in range(m):
            curr = [0] * n

            for j in range(n):
                if i == 0 and j == 0:
                    curr[j] = grid[i][j]
                    continue

                if i > 0:
                    up = prev[j]
                else:
                    up = float("inf")

                if j > 0:
                    left = curr[j-1]
                else:
                    left = float("inf")

                curr[j] = grid[i][j] + min(up, left)

            prev = curr

        return prev[n-1]