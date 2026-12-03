class Solution:
    def stoneGameIII(self, stoneValue: List[int]) -> str:
        dp = dict()
        def dfs(i: int) -> int:
            if i >= len(stoneValue):
                return 0
            if i in dp:
                return dp[i]
            res = float("-inf")
            prefix = 0
            for j in range(3):
                if i + j == len(stoneValue):
                    break
                prefix += stoneValue[i + j]
                res = max(res, prefix - dfs(i + j + 1))
            dp[i] = res
            return res
        value = dfs(0)
        if value == 0:
            return "Tie"
        return "Alice" if value > 0 else "Bob"