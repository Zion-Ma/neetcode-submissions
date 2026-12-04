class Solution:
    def canReach(self, s: str, minJump: int, maxJump: int) -> bool:
        queue = deque([0])
        farthest = 0
        while queue:
            i = queue.popleft()
            start = max(i + minJump, farthest + 1)
            for j in range(start, min(i + maxJump + 1, len(s))):
                if s[j] == '1':
                    continue
                if j == len(s) - 1:
                    return True
                queue.append(j)
            farthest = i + maxJump
        return False