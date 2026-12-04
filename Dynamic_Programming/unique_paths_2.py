## Unique Paths 2 


# Recursion  T.C. 2^(M+N)  S.C. O(M+N) 

class Solution:
        def solve(self,i,j,obstacleGrid):
            if i==0 and j==0:
                if obstacleGrid[i][j]==1:
                    return 0
                return 1
            
            if i<0 or j<0:
                return 0
            
            if obstacleGrid[i][j]==1:
                return 0

            
            up = self.solve(i-1,j,obstacleGrid)
            left = self.solve(i,j-1,obstacleGrid)

            return up + left
        
        def uniquePathsWithObstacles(self, obstacleGrid: list[list[int]]) -> int:
            m = len(obstacleGrid)
            n = len(obstacleGrid[0])

            return self.solve(m-1 , n-1 , obstacleGrid)


# Memorization T.C. O(M*N)  S.C. O(M*N) + O(M+N)

class Solution:
        def solve(self,i,j,obstacleGrid,dp):
            if i==0 and j==0:
                if obstacleGrid[i][j]==1:
                    return 0
                return 1
            
            if i<0 or j<0:
                return 0
            
            if obstacleGrid[i][j]==1:
                return 0
            
            if dp[i][j]!=-1:
                return dp[i][j]
            
            up = self.solve(i-1,j,obstacleGrid,dp)
            left = self.solve(i,j-1,obstacleGrid,dp)

            dp[i][j] = up + left
            return dp[i][j]
             
        def uniquePathsWithObstacles(self, obstacleGrid: list[list[int]]) -> int:
            m = len(obstacleGrid)
            n = len(obstacleGrid[0])
            dp = [[-1 for _ in range(n)]for _ in range(m)]

            return self.solve(m-1 , n-1 , obstacleGrid,dp)


# Tabulation T.C. O(M*N)  S.C. O(M*N)

class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: list[list[int]]) -> int:
        m = len(obstacleGrid)
        n = len(obstacleGrid[0])

        dp = [[-1 for _ in range(n)] for _ in range(m)]

        if obstacleGrid[0][0] == 1:
            return 0

        dp[0][0] = 1

        for i in range(m):
            for j in range(n):
                if i == 0 and j == 0:
                    continue

                if obstacleGrid[i][j] == 1:
                    dp[i][j] = 0
                    continue

                if i == 0:
                    up = 0
                else:
                    up = dp[i-1][j]

                if j == 0:
                    left = 0
                else:
                    left = dp[i][j-1]

                dp[i][j] = up + left

        return dp[m-1][n-1]
    
    

# Tabulation with Space Optimization T.C. O(M*N) S.C. O(N)

class Solution(object):
    def uniquePathsWithObstacles(self, obstacleGrid):
        m  = len(obstacleGrid)
        n = len(obstacleGrid[0])
        prev = [0] * n
        
        if obstacleGrid[0][0] == 1:
            return 0

        prev[0] = 1

        for i in range(0,m):
            curr = [0] * n

            for j in range(0,n):
                if i == 0 and j == 0:
                    curr[j] = 1
                    continue

                if obstacleGrid[i][j] == 1:
                    curr[j] = 0
                    continue

                if i > 0:
                    up = prev[j]
                else:
                    up = 0
                if j > 0:
                    left = curr[j-1]
                else:
                    left = 0
                curr[j] = up + left
                
            prev = curr
        return prev[n-1]