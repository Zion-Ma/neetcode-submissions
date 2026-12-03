class Solution:
    def stoneGameII(self, piles: List[int]) -> int:
        dp = dict()
        def dfs(alice: bool, i: int, M: int) -> int:
            if i == len(piles):
                return 0
            if (alice, i, M) in dp:
                return dp[(alice, i, M)]
            res = 0 if alice else float("inf")
            prefix = 0
            for X in range(1, 2 * M + 1):
                if i + X > len(piles):
                    break
                prefix += piles[i + X - 1]
                if alice:
                    res = max(res, prefix + dfs(not alice, i + X, max(X, M)))
                else:
                    res = min(res, dfs(not alice, i + X, max(X, M)))
                dp[(alice, i, M)] = res
            return res
        return dfs(True, 0, 1)