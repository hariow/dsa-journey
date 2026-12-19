## Longest Palindromic Subsequence

class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        n = len(text1)
        m = len(text2)
        dp = [[-1 for _ in range(m + 1)] for _ in range(n + 1)]

        def solve(ind1: int, ind2: int) -> int:
            if ind1 == 0 or ind2 == 0:
                return 0
            if dp[ind1][ind2] != -1:
                return dp[ind1][ind2]
            if text1[ind1 - 1] == text2[ind2 - 1]:
                dp[ind1][ind2] = 1 + solve(ind1 - 1, ind2 - 1)
            else:
                dp[ind1][ind2] = 0 + max(solve(ind1 - 1, ind2), solve(ind1, ind2 - 1))
            return dp[ind1][ind2]

        return solve(n, m)

    def longestPalindromeSubseq(self, s: str) -> int:
        s1 = s
        s2 = s[::-1]
        return self.longestCommonSubsequence(s1, s2)