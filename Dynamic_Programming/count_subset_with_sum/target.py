## Count Subset with Sum


## Recursion  T.C. O(2^N)  S.C. O(N)

class Solution:
    def perfectSum(self, arr: list[int], target: int) -> int:

        def func(index, total):
            if index == 0:
                if total == 0 and arr[0] == 0:
                    return 2

                if total == 0 or arr[0] == total:
                    return 1

                return 0

            if arr[index] > total:
                pick = 0
            else:
                pick = func(index - 1, total - arr[index])

            not_pick = func(index - 1, total)

            return pick + not_pick

        return func(len(arr) - 1, target)


## Memorization  T.C. O(N*K)  S.C. O(N*K) + O(N)

class Solution:
    def perfectSum(self, arr: list[int], target: int) -> int:
        
        dp=[[-1 for _ in range(0,target+1)]for _ in range(len(arr))]

        def func(index, total,dp):
            if index == 0:
                if total == 0 and arr[0] == 0:
                    return 2

                if total == 0 or arr[0] == total:
                    return 1

                return 0
            
            if dp[index][total]!=-1:
                return dp[index][total]
            
            
            if arr[index] > total:
                pick = 0
            else:
                pick = func(index - 1, total - arr[index],dp)

            not_pick = func(index - 1, total,dp)

            dp[index][total]= pick + not_pick
            return dp[index][total]

        return func(len(arr) - 1, target,dp)


## Tabulation  T.C. O(N*K)  S.C. O(N*K) 

class Solution:
    def perfectSum(self, arr: list[int], target: int) -> int:

        n = len(arr)
        dp = [[0 for _ in range(target + 1)] for _ in range(n)]

        if arr[0] == 0:
            dp[0][0] = 2
        else:
            dp[0][0] = 1
            if arr[0] <= target:
                dp[0][arr[0]] = 1

        for index in range(1, n):
            for total in range(target + 1):

                if arr[index] > total:
                    pick = 0
                else:
                    pick = dp[index - 1][total - arr[index]]

                not_pick = dp[index - 1][total]

                dp[index][total] = pick + not_pick

        return dp[n - 1][target]
    

## Tabulation with space optimization  T.C. O(N*K)  S.C. O(K)
class Solution:
    def perfectSum(self, arr: list[int], target: int) -> int:

        n = len(arr)

        prev = [0 for _ in range(target + 1)]

        if arr[0] == 0:
            prev[0] = 2
        else:
            prev[0] = 1
            if arr[0] <= target:
                prev[arr[0]] = 1

        for index in range(1, n):
            curr = [0 for _ in range(target + 1)]

            for total in range(target + 1):
                if arr[index] > total:
                    pick = 0
                else:
                    pick = prev[total - arr[index]]

                not_pick = prev[total]

                curr[total] = pick + not_pick

            prev = curr

        return prev[target]