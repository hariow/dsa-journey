## Minimum Insertion Steps to Make a String Palindrome


## Memorization  T.C. O(N^2)  S.C. O(N^2) + RECURSION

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
                self.solve(text1, text2, ind1, ind2 - 1, dp),
            )
        return dp[ind1][ind2]

    def minInsertions(self, s: str) -> int:
        s1 = s
        s2 = s[::-1]
        n = len(s1)
        m = len(s2)
        dp = [[-1 for _ in range(m + 1)] for _ in range(n + 1)]
        lcs = self.solve(s1, s2, n, m, dp)
        return len(s) - lcs
    
    
    
## Tabulation  T.C. O(N^2)   S.C. O(N^2)

class Solution:
    def minInsertions(self, s: str) -> int:
        s1 = s
        s2 = s[::-1]

        n = len(s1)
        m = len(s2)

        dp = [[0] * (m + 1) for _ in range(n + 1)]

        for ind1 in range(1, n + 1):
            for ind2 in range(1, m + 1):
                if s1[ind1 - 1] == s2[ind2 - 1]:
                    dp[ind1][ind2] = 1 + dp[ind1 - 1][ind2 - 1]
                else:
                    dp[ind1][ind2] = max(
                        dp[ind1 - 1][ind2],
                        dp[ind1][ind2 - 1]
                    )

        lps = dp[n][m]
        return n - lps
    

## Tabulation with space optimization   T.C. O(N^2)  S.C. O(N)

class Solution:
    def minInsertions(self, s: str) -> int:
        s1 = s
        s2 = s[::-1]

        n = len(s1)
        m = len(s2)

        prev = [0] * (m + 1)

        for ind1 in range(1, n + 1):
            curr = [0] * (m + 1)

            for ind2 in range(1, m + 1):
                if s1[ind1 - 1] == s2[ind2 - 1]:
                    curr[ind2] = 1 + prev[ind2 - 1]
                else:
                    curr[ind2] = max(
                        prev[ind2],
                        curr[ind2 - 1]
                    )

            prev = curr

        lps = prev[m]
        return n - lps





