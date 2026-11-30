## House Robber


# Recursion  T.C. O(2^n)  S.C. O(N)

class Solution:
    def rob(self, nums: list[int]) -> int:

        def func(index):
            if index == 0:
                return nums[index]

            if index < 0:
                return 0

            pick = nums[index] + func(index-2)
            not_pick = func(index-1)

            return max(pick, not_pick)

        return func(len(nums)-1)


## Memorization T.C. 0(N)  S.C. O(N)

class Solution:
    def rob(self, nums: list[int]) -> int:
        dp = [-1] * len(nums)

        def func(index, dp):
            if index < 0:
                return 0

            if index == 0:
                return nums[index]

            if dp[index] != -1:
                return dp[index]

            pick = nums[index] + func(index-2, dp)
            not_pick = func(index-1, dp)

            dp[index] = max(pick, not_pick)
            return dp[index]

        return func(len(nums)-1, dp)



## Tabulation   T.C. 0(N)  S.C. O(N)

class Solution:
    def rob(self, nums: list[int]) -> int:
        dp = [-1] * len(nums)

        dp[0]=nums[0]

        for index in range(1,len(nums)):
            if index > 1:
                pick = nums[index] + dp[index-2]
            
            else:
                pick = nums[index]
            
            not_pick = 0 + dp[index-1]

            dp[index] = max(pick,not_pick)
        
        return dp[-1]
    

## Tabulation Space Optimization   T.C. 0(N)  S.C. O(1)

class Solution:
    def rob(self, nums: list[int]) -> int:
        
        prev = nums[0]
        prev2 = 0
    
        for index in range(1,len(nums)):
            if index > 1:
                pick = nums[index] + prev2
            
            else:
                pick = nums[index]
            
            not_pick = 0 + prev

            curr = max(pick,not_pick)
            prev2 = prev
            prev = curr
        
        return prev