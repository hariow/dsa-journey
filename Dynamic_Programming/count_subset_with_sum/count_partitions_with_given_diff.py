##  Count Partitions with Given Difference  T.C. O(N*K)  S.C. O(K)


class Solution:
    def perfectSum(self, arr, target):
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

    def countPartitions(self, arr, d):
        total = sum(arr)

        if (total - d) < 0 or (total - d) % 2 != 0:
            return 0

        target = (total - d) // 2
        return self.perfectSum(arr, target)