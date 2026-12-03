class Solution:
    def stoneGameIII(self, stoneValue: List[int]) -> str:
        dp = dict()
        def dfs(alice: bool, i: int) -> int:
            if i == len(stoneValue):
                return 0
            if (alice, i) in dp:
                return dp[(alice, i)]
            res = float("-inf") if alice else float("inf")
            prefix = 0
            for j in range(0, 3):
                if i + j == len(stoneValue):
                    break
                prefix += stoneValue[i + j]
                if alice:
                    res = max(res, prefix + dfs(not alice, i + j + 1))
                else:
                    res = min(res, dfs(not alice, i + j + 1))
            dp[(alice, i)] = res
            return res
        alice_value = dfs(True, 0)
        half = sum(stoneValue) / 2
        if alice_value > half:
            return "Alice"
        elif alice_value < half:
            return "Bob"
        else:
            return "Tie"

