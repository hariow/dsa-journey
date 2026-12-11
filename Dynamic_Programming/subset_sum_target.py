## Subset Sum Equal to Target | Pick/Not-Pick DP


## Recursion  T.C. O(2^N)  S.C. O (N)

class Solution:
    def isSubsetSum(self, arr: list[int], sum: int) -> bool:
        def func(index, total):
            if total == 0:
                return True

            if index == 0:
                return arr[0] == total

            if arr[index] > total:
                pick = False
            else:
                pick = func(index - 1, total - arr[index])

            not_pick = func(index - 1, total)

            return pick or not_pick

        return func(len(arr) - 1, sum)
    

## Memorization  T.C. O(N*K)  S.C. O(N*K) + O(N)

class Solution:
    def isSubsetSum(self, arr: list[int], sum: int) -> bool:
        n = len(arr)
        dp = [[-1 for _ in range(sum + 1)] for _ in range(n)]

        def func(index, total):
            if total == 0:
                return True

            if index == 0:
                return arr[0] == total

            if dp[index][total] != -1:
                return dp[index][total]

            if arr[index] > total:
                pick = False
            else:
                pick = func(index - 1, total - arr[index])

            not_pick = func(index - 1, total)

            dp[index][total] = pick or not_pick
            return dp[index][total]

        return func(n - 1, sum)


## Tabulation  T.C. O(N*K)  S.C. O(N*K) 

class Solution:
    def isSubsetSum(self, arr: list[int], sum: int) -> bool:
        n = len(arr)
        dp = [[False for _ in range(sum + 1)] for _ in range(n)]

        for i in range(n):
            dp[i][0] = True

        if arr[0] <= sum:
            dp[0][arr[0]] = True

        for index in range(1, n):
            for total in range(sum + 1):
                if arr[index] > total:
                    pick = False
                else:
                    pick = dp[index - 1][total - arr[index]]

                not_pick = dp[index - 1][total]

                dp[index][total] = pick or not_pick

        return dp[n - 1][sum]
    

## Tabulation with space optimization   T.C. O(N*K)  S.C. O(K) 

class Solution:
    def isSubsetSum(self, arr: list[int], sum: int) -> bool:
        n = len(arr)

        prev = [False for _ in range(sum + 1)]
        prev[0] = True

        if arr[0] <= sum:
            prev[arr[0]] = True

        for index in range(1, n):
            curr = [False for _ in range(sum + 1)]

            for total in range(sum + 1):
                if arr[index] > total:
                    pick = False
                else:
                    pick = prev[total - arr[index]]

                not_pick = prev[total]

                curr[total] = pick or not_pick

            prev = curr

        return prev[sum]