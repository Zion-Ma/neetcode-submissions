class Solution:
    def stoneGameIII(self, stoneValue: List[int]) -> str:
        dp = [float("-inf") for _ in range(len(stoneValue))]
        def dfs(i: int) -> int:
            if i >= len(stoneValue):
                return 0
            if dp[i] != float("-inf"):
                return dp[i]
            prefix = 0
            for j in range(3):
                if i + j == len(stoneValue):
                    break
                prefix += stoneValue[i + j]
                dp[i] = max(dp[i], prefix - dfs(i + j + 1))
            return dp[i]
        value = dfs(0)
        if value == 0:
            return "Tie"
        return "Alice" if value > 0 else "Bob"