class Solution:
    def canReach(self, s: str, minJump: int, maxJump: int) -> bool:
        if s[-1] == '1':
            return False
        n = len(s)
        dp = [False for _ in range(n)]
        dp[-1] = True
        for i in range(n - 2, -1, -1):
            if s[i] == '1':
                continue
            res = False
            for j in range(minJump, maxJump + 1):
                if i + j >= n:
                    break
                res |= dp[i + j]
            dp[i] = res
        return dp[0]
                