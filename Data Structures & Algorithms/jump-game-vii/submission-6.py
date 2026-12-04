class Solution:
    def canReach(self, s: str, minJump: int, maxJump: int) -> bool:
        if s[-1] == '1':
            return False
        n = len(s)
        dp = [False] * n
        dp[-1] = True
        cnt = 0  # number of True values in dp[i+minJump .. i+maxJump]
        for i in range(n - 2, -1, -1):
            if i + minJump < n and dp[i + minJump]:
                cnt += 1          # enters the window
            if i + maxJump + 1 < n and dp[i + maxJump + 1]:
                cnt -= 1          # leaves the window
            dp[i] = s[i] == '0' and cnt > 0
        return dp[0]
            
        
