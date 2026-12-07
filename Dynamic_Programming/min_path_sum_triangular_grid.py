## Minimum Path Sum Triangular Grid


## Recursion T.C: O(2^N)  S.C: O(N) - Recursion Stack

class Solution:
    def minimumTotal(self, triangle: list[list[int]]) -> int:
        n = len(triangle)

        def func(i, j):
            if i == n - 1:
                return triangle[i][j]

            down = func(i + 1, j)
            diagonal = func(i + 1, j + 1)

            return triangle[i][j] + min(down, diagonal)

        return func(0, 0)
    

## Memorization T.C: O(N^2)  S.C: O(N^2) DP + O(N) Stack


class Solution:
    def minimumTotal(self, triangle: list[list[int]]) -> int:
        n = len(triangle)
        dp = [[None] * n for _ in range(n)]

        def func(i, j):
            if i == n - 1:
                return triangle[i][j]

            if dp[i][j] is not None:
                return dp[i][j]

            down = func(i + 1, j)
            diagonal = func(i + 1, j + 1)

            dp[i][j] = triangle[i][j] + min(down, diagonal)
            return dp[i][j]

        return func(0, 0)


## Tabulation  T.C: O(N^2)  S.C: O(N^2) - DP Array


class Solution:
    def minimumTotal(self, triangle: list[list[int]]) -> int:
        n = len(triangle)
        dp = [[0] * n for _ in range(n)]

        for j in range(n):
            dp[n - 1][j] = triangle[n - 1][j]

        for i in range(n - 2, -1, -1):
            for j in range(i + 1):
                down = dp[i + 1][j]
                diagonal = dp[i + 1][j + 1]

                dp[i][j] = triangle[i][j] + min(down, diagonal)

        return dp[0][0]


## Tabulation with Space Optimization T.C: O(N^2)  S.C: O(N) - Auxiliary Array

class Solution:
    def minimumTotal(self, triangle: list[list[int]]) -> int:
        n = len(triangle)
        front = triangle[n - 1][:]

        for i in range(n - 2, -1, -1):
            curr = [0] * (i + 1)

            for j in range(i + 1):
                down = front[j]
                diagonal = front[j + 1]

                curr[j] = triangle[i][j] + min(down, diagonal)

            front = curr

        return front[0]
    