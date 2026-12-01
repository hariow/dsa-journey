## House Robber 2


# Recursion  T.C. O(2^N)  S.C. O(N)

class Solution:

    def solve(self, index, nums):
        if index < 0:
            return 0

        if index == 0:
            return nums[index]

        pick = nums[index] + self.solve(index-2, nums)
        notpick = self.solve(index-1, nums)

        return max(pick, notpick)

    def rob(self, nums: list[int]) -> int:
        if len(nums)==1:
            return nums[0]

        n = len(nums)
        ans1 = self.solve(n-2, nums[0:n-1])
        ans2 = self.solve(n-2, nums[1:n])
        return max(ans1,ans2)
    

## Memorization  T.C. O(N)  S.C. O(N)


class Solution:

    def solve(self, index, nums,dp):
        if index < 0:
            return 0

        if index == 0:
            return nums[index]

        if dp[index]!=-1:
            return dp[index]

        pick = nums[index] + self.solve(index-2, nums,dp)
        notpick = self.solve(index-1, nums,dp)

        dp[index] = max(pick, notpick)
        return dp[index]

    def rob(self, nums: list[int]) -> int:
        if len(nums)==1:
            return nums[0]

        n = len(nums)

        dp = [-1]*(n-1)

        ans1 = self.solve(n-2, nums[0:n-1],dp)

        dp = [-1]*(n-1)
        
        ans2 = self.solve(n-2, nums[1:n],dp)
        return max(ans1,ans2)



## Tabulation  T.C. O(N)  S.C. O(N)

class Solution:

    def solve(self, nums):
        n = len(nums)

        dp = [-1] * n
        dp[0] = nums[0]

        for index in range(1, n):
            if index > 1:
                pick = nums[index] + dp[index-2]
            else:
                pick = nums[index]

            not_pick = dp[index-1]

            dp[index] = max(pick, not_pick)

        return dp[n-1]

    def rob(self, nums: list[int]) -> int:
        if len(nums) == 1:
            return nums[0]

        n = len(nums)

        ans1 = self.solve(nums[0:n-1])
        ans2 = self.solve(nums[1:n])

        return max(ans1, ans2)
    


## Tabulation with Space Optimization T.C. O(N)  S.C. O(1)

class Solution:

    def solve(self, nums):
        n = len(nums)
        prev = nums[0]
        prev2 = 0

        for index in range(1, n):
            if index > 1:
                pick = nums[index] + prev2
            else:
                pick = nums[index]

            not_pick = prev

            curr = max(pick, not_pick)
            prev2=prev
            prev=curr

        return prev

    def rob(self, nums: list[int]) -> int:
        if len(nums) == 1:
            return nums[0]

        n = len(nums)

        ans1 = self.solve(nums[0:n-1])
        ans2 = self.solve(nums[1:n])

        return max(ans1, ans2)