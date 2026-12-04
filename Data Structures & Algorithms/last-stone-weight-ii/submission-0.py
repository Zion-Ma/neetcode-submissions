class Solution:
    def lastStoneWeightII(self, stones: List[int]) -> int:
        stoneSum = sum(stones)
        target = math.ceil(stoneSum / 2)
        def dfs(i: int, total: int) -> int:
            if i == len(stones) or total >= target:
                return abs(total - (stoneSum - total))
            if (i, total) in dp:
                return dp[(i, total)]
            dp[(i, total)] = min(dfs(i + 1, total), dfs(i + 1, total + stones[i]))
            return dp[(i, total)]
        dp = dict()
        return dfs(0, 0)
            