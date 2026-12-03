## Unique Paths 


# Recursion  T.C. 2^(M*N)  S.C. O(M+N)  

class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        def func(i,j):
            if i==0 and j==0:
                return 1
            if i<0 or j<0:
                return 0
            
            up = func(i-1,j)
            left = func(i,j-1)

            return up + left

        return func(m-1,n-1)        


# Memorization T.C. O(M*N)  S.C. O(M*N) + O(M+N)

class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        dp = [[-1 for _ in range(n)] for _ in range(m)]
        def func(i,j,dp) :
            if i==0 and j==0:
                return 1
            if i<0 or j<0:
                return 0
            if dp[i][j]!=-1:
                return dp[i][j]
            
            up = func(i-1,j,dp)
            left = func(i,j-1,dp)

            dp[i][j] = up + left
            return dp[i][j]

        return func(m-1,n-1,dp)        
    

# Tabulation T.C. O(M*N)  S.C. O(M*N) 

class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        dp = [[-1 for _ in range(n)] for _ in range(m)]
        dp[0][0] = 1

        for i in range(m):
            for j in range(n):
                if i == 0 and j == 0:
                    continue

                if i > 0:
                    up = dp[i-1][j]
                else:
                    up = 0

                if j > 0:
                    left = dp[i][j-1]
                else:
                    left = 0

                dp[i][j] = up + left

        return dp[m-1][n-1]
    

# Tabulation with Space Optimization T.C. O(M*N) S.C. O(N)

class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        prev = [0 for _ in range(n)]

        for i in range(m):
            curr = [0 for _ in range(n)]

            for j in range(n):
                if i == 0 and j == 0:
                    curr[j] = 1
                    continue

                up = prev[j]

                if j > 0:
                    left = curr[j-1]
                else:
                    left = 0

                curr[j] = up + left

            prev = curr

        return prev[n-1]