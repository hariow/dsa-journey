## Cherry Pickup II 


## Recursion

# T.C: O(9^R)
# S.C: O(R)

class Solution:
    def cherryPickup(self, grid: list[list[int]]) -> int:
        r = len(grid)
        c = len(grid[0])

        def func(i, j1, j2):
            if j1 < 0 or j1 >= c or j2 < 0 or j2 >= c:
                return float("-inf")

            if i == r - 1:
                if j1 == j2:
                    return grid[i][j1]
                return grid[i][j1] + grid[i][j2]

            cherries = grid[i][j1]
            if j1 != j2:
                cherries += grid[i][j2]

            maxi = float("-inf")

            for dj1 in [-1, 0, 1]:
                for dj2 in [-1, 0, 1]:
                    maxi = max(maxi, func(i + 1, j1 + dj1, j2 + dj2))

            return cherries + maxi

        return func(0, 0, c - 1)


## Memorization


# T.C: O(R * C^2)
# S.C: O(R * C^2) + O(R) recursion stack

class Solution:
    def cherryPickup(self, grid: list[list[int]]) -> int:
        r = len(grid)
        c = len(grid[0])

        dp = [[[None] * c for _ in range(c)] for _ in range(r)]

        def func(i, j1, j2):
            if j1 < 0 or j1 >= c or j2 < 0 or j2 >= c:
                return float("-inf")

            if i == r - 1:
                if j1 == j2:
                    return grid[i][j1]
                return grid[i][j1] + grid[i][j2]

            if dp[i][j1][j2] is not None:
                return dp[i][j1][j2]

            cherries = grid[i][j1]
            if j1 != j2:
                cherries += grid[i][j2]

            maxi = float("-inf")

            for dj1 in [-1, 0, 1]:
                for dj2 in [-1, 0, 1]:
                    maxi = max(maxi, func(i + 1, j1 + dj1, j2 + dj2))

            dp[i][j1][j2] = cherries + maxi
            return dp[i][j1][j2]

        return func(0, 0, c - 1)


## Tabulation


# T.C: O(R * C^2)
# S.C: O(R * C^2)

class Solution:
    def cherryPickup(self, grid: list[list[int]]) -> int:
        r = len(grid)
        c = len(grid[0])

        dp = [[[0] * c for _ in range(c)] for _ in range(r)]

        for j1 in range(c):
            for j2 in range(c):
                dp[r - 1][j1][j2] = (
                    grid[r - 1][j1] if j1 == j2
                    else grid[r - 1][j1] + grid[r - 1][j2]
                )

        for i in range(r - 2, -1, -1):
            for j1 in range(c):
                for j2 in range(c):
                    cherries = grid[i][j1]
                    if j1 != j2:
                        cherries += grid[i][j2]

                    maxi = float("-inf")

                    for dj1 in [-1, 0, 1]:
                        for dj2 in [-1, 0, 1]:
                            nj1 = j1 + dj1
                            nj2 = j2 + dj2

                            if 0 <= nj1 < c and 0 <= nj2 < c:
                                maxi = max(maxi, dp[i + 1][nj1][nj2])

                    dp[i][j1][j2] = cherries + maxi

        return dp[0][0][c - 1]


## Tabulation Space Opimization


# T.C: O(R * C^2)
# S.C: O(C^2)

class Solution:
    def cherryPickup(self, grid: list[list[int]]) -> int:
        r = len(grid)
        c = len(grid[0])

        front = [[0] * c for _ in range(c)]

        for j1 in range(c):
            for j2 in range(c):
                front[j1][j2] = (
                    grid[r - 1][j1] if j1 == j2
                    else grid[r - 1][j1] + grid[r - 1][j2]
                )

        for i in range(r - 2, -1, -1):
            curr = [[0] * c for _ in range(c)]

            for j1 in range(c):
                for j2 in range(c):
                    cherries = grid[i][j1]
                    if j1 != j2:
                        cherries += grid[i][j2]

                    maxi = float("-inf")

                    for dj1 in [-1, 0, 1]:
                        for dj2 in [-1, 0, 1]:
                            nj1 = j1 + dj1
                            nj2 = j2 + dj2

                            if 0 <= nj1 < c and 0 <= nj2 < c:
                                maxi = max(maxi, front[nj1][nj2])

                    curr[j1][j2] = cherries + maxi

            front = curr

        return front[0][c - 1]
