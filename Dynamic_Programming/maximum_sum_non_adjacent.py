
class Solution:
    def maximumNonAdjacentSum(self, nums):
        n = len(nums)

        prev = nums[0]
        prev2 = 0

        for i in range(1, n):
            take = nums[i] + prev2
            not_take = prev

            curr = max(take, not_take)

            prev2 = prev
            prev = curr

        return prev
