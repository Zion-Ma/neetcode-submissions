class Solution:
    def minPathSum(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        dp = [[0 for _ in range(n)] for _ in range(m)]
        prefix = 0
        for i in range(m):
            prefix += grid[i][0]
            dp[i][0] = prefix
        prefix = 0
        for j in range(n):
            prefix += grid[0][j]
            dp[0][j] = prefix
        for i in range(1, m):
            for j in range(1, n):
                dp[i][j] = grid[i][j] + min(dp[i - 1][j], dp[i][j - 1])
        return dp[-1][-1]