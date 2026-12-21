## Delete Operation for Two Strings

class Solution:
    def solve(self, text1: str, text2: str, ind1: int, ind2: int, dp) -> int:
        if ind1 == 0 or ind2 == 0:
            return 0
        if dp[ind1][ind2] != -1:
            return dp[ind1][ind2]
        if text1[ind1 - 1] == text2[ind2 - 1]:
            dp[ind1][ind2] = 1 + self.solve(text1, text2, ind1 - 1, ind2 - 1, dp)
        else:
            dp[ind1][ind2] = 0 + max(
                self.solve(text1, text2, ind1 - 1, ind2, dp),
                self.solve(text1, text2, ind1, ind2 - 1, dp)
            )
        return dp[ind1][ind2]

    def minDistance(self, word1: str, word2: str) -> int:
        n = len(word1)
        m = len(word2)
        dp = [[-1 for _ in range(m + 1)] for _ in range(n + 1)]
        lcs = self.solve(word1, word2, n, m, dp)
        return n + m - (2 * lcs)