## Geek's Training 


# Recursion  T.C. (3^N)  S.C. O(N)

class Solution:
    def maximumPoints(self, mat):
        n = len(mat)

        def func(day, last):
            if day == 0:
                maxi = 0
                for i in range(3):
                    if i != last:
                        maxi = max(maxi, mat[day][i])
                return maxi

            maxi = 0

            for i in range(3):
                if i != last:
                    maxi = max(maxi, mat[day][i] + func(day-1, i))

            return maxi

        return func(n-1, 3)
    
    
## Memorization  T.C. (O(N*4*3) = O(N)   S.C. O(N*4) = O(N)

class Solution:
    def maximumPoints(self, mat):
        n = len(mat)
        dp = [[-1] * 4 for _ in range(n)]

        def func(day, last):
            if day == 0:
                maxi = 0
                for i in range(3):
                    if i != last:
                        maxi = max(maxi, mat[day][i])
                return maxi

            if dp[day][last] != -1:
                return dp[day][last]

            maxi = 0

            for i in range(3):
                if i != last:
                    maxi = max(maxi, mat[day][i] + func(day-1, i))

            dp[day][last] = maxi
            return dp[day][last]

        return func(n-1, 3)


## Tabulation  T.C.  O(N)   S.C. O(N)

class Solution:
    def maximumPoints(self, mat):
        n = len(mat)

        dp = [[0] * 4 for _ in range(n)]

        # Base case: day 0
        for last in range(4):
            maxi = 0

            for i in range(3):
                if i != last:
                    maxi = max(maxi, mat[0][i])

            dp[0][last] = maxi

        # Build DP for remaining days
        for day in range(1, n):
            for last in range(4):
                maxi = 0

                for i in range(3):
                    if i != last:
                        maxi = max(maxi, mat[day][i] + dp[day-1][i])

                dp[day][last] = maxi

        return dp[n-1][3]
    
    
## Tabulation Space Opimization  T.C.  O(N)   S.C. O(1)


class Solution:
    def maximumPoints(self, mat):
        n = len(mat)

        prev = [0] * 4

        # Base case: day 0
        for last in range(4):
            maxi = 0

            for i in range(3):
                if i != last:
                    maxi = max(maxi, mat[0][i])

            prev[last] = maxi

        # Remaining days
        for day in range(1, n):
            curr = [0] * 4

            for last in range(4):
                maxi = 0

                for i in range(3):
                    if i != last:
                        maxi = max(maxi, mat[day][i] + prev[i])

                curr[last] = maxi

            prev = curr

        return prev[3]