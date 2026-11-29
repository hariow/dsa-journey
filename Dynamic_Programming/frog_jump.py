## Frog Jump


## Recursion  T.C.-->2^n  S.C.-->O(N)

class Solution:
    def minCost(self, height: list[int]) -> int:
        def func(index):
            if index==0:
                return 0
            
            jump1 = func(index-1) + abs(height[index] - height[index-1])
            
            if index>1:
                jump2 = func(index-2) + abs(height[index] - height[index-2])
            else:
                jump2=float("inf")
            
            return min(jump1,jump2)
        
        return func(len(height)-1)


## Memorization T.C.-->O(N)  S.C.-->O(N)

class Solution:
    def minCost(self, height: list[int]) -> int:
        dp=[-1]*(len(height)+1)
        
        def func(index,dp):
            if index==0:
                return 0
                
            if dp[index]!=-1:
                return dp[index]
                
            jump1 = func(index-1,dp) + abs(height[index] - height[index-1])
            
            if index>1:
                jump2 = func(index-2,dp) + abs(height[index] - height[index-2])
            else:
                jump2=float("inf")
            
            dp[index] = min(jump1,jump2)
            return dp[index]
        
        return func(len(height) - 1,dp)



## Tabulation  T.C.-->O(N)  S.C.-->O(N)

class Solution:
    def minCost(self, height: list[int]) -> int:
        n = len(height)
        dp = [-1] * n

        dp[0] = 0

        for index in range(1, n):
            jump1 = dp[index-1] + abs(height[index] - height[index-1])

            if index > 1:
                jump2 = dp[index-2] + abs(height[index] - height[index-2])
            else:
                jump2 = float("inf")

            dp[index] = min(jump1, jump2)

        return dp[n-1]
    


## Tabulation Space Optimization  T.C.-->O(N)  S.C.-->O(1)

class Solution:
    def minCost(self, height: list[int]) -> int:
        n = len(height)
        
        prev=0
        prev2=0


        for index in range(1, n):
            jump1 = prev + abs(height[index] - height[index-1])

            if index > 1:
                jump2 = prev2 + abs(height[index] - height[index-2])
            else:
                jump2 = float("inf")

            curr = min(jump1, jump2)
            
            prev2=prev
            prev=curr

        return prev