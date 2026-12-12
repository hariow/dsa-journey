## Partition Set Into 2 Subsets with Min Absolute Sum Difference


## Tabulation  T.C  O(N*TOTAL)  S.C. O(N*TOTAL)  

class Solution:
    def minDifference(self, arr: list[int]) -> int:
        n = len(arr)
        total = sum(arr)

        dp = [[False for _ in range(total + 1)] for _ in range(n)]

        for index in range(n):
            dp[index][0] = True

        if arr[0] <= total:
            dp[0][arr[0]] = True

        for index in range(1, n):
            for target in range(total + 1):
                if arr[index] > target:
                    pick = False
                else:
                    pick = dp[index - 1][target - arr[index]]

                not_pick = dp[index - 1][target]
                dp[index][target] = pick or not_pick

        min_diff = float("inf")

        for s1 in range(total // 2 + 1):
            if dp[n - 1][s1]:
                s2 = total - s1
                min_diff = min(min_diff, abs(s1 - s2))

        return min_diff
    

## Tabulation with space optimization   T.C  O(N*TOTAL)  S.C. O(N*TOTAL)  

class Solution:
    def minDifference(self, arr):
        total = sum(arr)

        dp = [False] * (total + 1)
        dp[0] = True

        for num in arr:
            for j in range(total, num - 1, -1):
                dp[j] = dp[j] or dp[j - num]

        ans = float("inf")
        for j in range(total // 2 + 1):
            if dp[j]:
                ans = min(ans, total - 2 * j)

        return ans