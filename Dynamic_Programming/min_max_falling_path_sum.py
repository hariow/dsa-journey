# Minimum/Maximum Falling Path Sum

## Recursion T.C. O(3^N) S.C. O(N)

class Solution:
    def func(self, i, j, matrix, c):
        if j < 0 or j >= c:
            return float("inf")

        if i == 0:
            return matrix[0][j]

        up = matrix[i][j] + self.func(i-1, j, matrix, c)
        left = matrix[i][j] + self.func(i-1, j-1, matrix, c)
        right = matrix[i][j] + self.func(i-1, j+1, matrix, c)

        return min(left, up, right)

    def minFallingPathSum(self, matrix: list[list[int]]) -> int:
        mini = float("inf")
        r = len(matrix)
        c = len(matrix[0])

        for j in range(c):
            mini = min(mini, self.func(r-1, j, matrix, c))

        return mini


## Memorization T.C.  O(R × C)  S.C. O(R × C) 	O(R × C)  O(R)


class Solution:
    def func(self, i, j, matrix, c,dp):
        if j < 0 or j >= c:
            return float("inf")

        if i == 0:
            return matrix[0][j]

        if dp[i][j]!=None:
            return dp[i][j]

        up = matrix[i][j] + self.func(i-1, j, matrix, c,dp)
        left = matrix[i][j] + self.func(i-1, j-1, matrix, c,dp)
        right = matrix[i][j] + self.func(i-1, j+1, matrix, c,dp)

        dp[i][j]= min(left, up, right)
        return dp[i][j]


    def minFallingPathSum(self, matrix: list[list[int]]) -> int:
        mini = float("inf")
        r = len(matrix)
        c = len(matrix[0])
        dp = [[None for _ in range(c)]for _ in range(r)]

        for j in range(c):
            mini = min(mini, self.func(r-1, j, matrix, c,dp))

        return mini


## Tabulation  T.C.  O(R × C)  S.C. O(R × C)  O(R × C) 


class Solution:
    def minFallingPathSum(self, matrix: list[list[int]]) -> int:
        r = len(matrix)
        c = len(matrix[0])

        dp = [[None for _ in range(c)] for _ in range(r)]

        for j in range(c):
            dp[0][j] = matrix[0][j]

        for i in range(1, r):
            for j in range(c):

                if j > 0:
                    left = matrix[i][j] + dp[i-1][j-1]
                else:
                    left = float("inf")

                up = matrix[i][j] + dp[i-1][j]

                if j < c-1:
                    right = matrix[i][j] + dp[i-1][j+1]
                else:
                    right = float("inf")

                dp[i][j] = min(left, up, right)

        mini = float("inf")

        for j in range(c):
            mini = min(mini, dp[r-1][j])

        return mini


## Tabulation with Space Optimization  T.C.  O(R × C)  S.C. O(C)


class Solution:
    def minFallingPathSum(self, matrix: list[list[int]]) -> int:
        r = len(matrix)
        c = len(matrix[0])

        prev = [None for _ in range(c)] 

        for j in range(c):
            prev[j] = matrix[0][j]

        for i in range(1, r):
            curr=[None]*c

            for j in range(c):

                if j > 0:
                    left = matrix[i][j] + prev[j-1]
                else:
                    left = float("inf")

                up = matrix[i][j] + prev[j]

                if j < c-1:
                    right = matrix[i][j] + prev[j+1]
                else:
                    right = float("inf")

                curr[j] = min(left, up, right)
            prev=curr


        return min(prev)
