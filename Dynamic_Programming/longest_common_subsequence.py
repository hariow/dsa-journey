## Longest Common Subsequence


## Longest Common Subsequence

## Recursion
## T.C. O(2^(N+M))
## S.C. O(N+M)

class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:

        def func(i, j):

            if i < 0 or j < 0:
                return 0

            if text1[i] == text2[j]:
                return 1 + func(i - 1, j - 1)

            return max(
                func(i - 1, j),
                func(i, j - 1)
            )

        return func(len(text1) - 1, len(text2) - 1)


## Memoization
## T.C. O(N*M)
## S.C. O(N*M) + O(N+M)

class Solution:
    def solve(self, ind1, ind2, text1, text2, dp):

        if ind1 < 0 or ind2 < 0:
            return 0

        if dp[ind1][ind2] != -1:
            return dp[ind1][ind2]

        if text1[ind1] == text2[ind2]:
            dp[ind1][ind2] = 1 + self.solve(
                ind1 - 1, ind2 - 1, text1, text2, dp
            )
            return dp[ind1][ind2]

        dp[ind1][ind2] = 0 + max(
            self.solve(ind1 - 1, ind2, text1, text2, dp),
            self.solve(ind1, ind2 - 1, text1, text2, dp)
        )

        return dp[ind1][ind2]

    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        n = len(text1)
        m = len(text2)

        # N x M
        dp = [[-1 for _ in range(m)] for _ in range(n)]

        return self.solve(n - 1, m - 1, text1, text2, dp)


## Tabulation
## T.C. O(N*M)
## S.C. O(N*M)

class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        n = len(text1)
        m = len(text2)

        # N x M
        dp = [[0 for _ in range(m + 1)] for _ in range(n + 1)]

        for ind1 in range(1, n + 1):
            for ind2 in range(1, m + 1):

                if text1[ind1 - 1] == text2[ind2 - 1]:
                    dp[ind1][ind2] = 1 + dp[ind1 - 1][ind2 - 1]

                else:
                    dp[ind1][ind2] = 0 + max(
                        dp[ind1 - 1][ind2],
                        dp[ind1][ind2 - 1]
                    )

        return dp[n][m]


## Tabulation with Space Optimization
## T.C. O(N*M)
## S.C. O(M)

class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        n = len(text1)
        m = len(text2)

        prev = [0] * (m + 1)

        for ind1 in range(1, n + 1):
            curr = [0] * (m + 1)

            for ind2 in range(1, m + 1):

                if text1[ind1 - 1] == text2[ind2 - 1]:
                    curr[ind2] = 1 + prev[ind2 - 1]

                else:
                    curr[ind2] = 0 + max(
                        prev[ind2],
                        curr[ind2 - 1]
                    )

            prev = curr

        return prev[m]
