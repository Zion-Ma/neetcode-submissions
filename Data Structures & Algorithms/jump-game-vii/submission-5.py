class Solution:
    def canReach(self, s: str, minJump: int, maxJump: int) -> bool:
        if s[-1] == '1':
            return False
        n = len(s)
        queue = deque([0])
        seen = set()
        while queue:
            curr = queue.popleft()
            for i in range(minJump, maxJump + 1):
                if curr + i >= n:
                    break
                if s[curr + i] == '1' or curr + i in seen:
                    continue
                if curr + i == n - 1:
                    return True
                queue.append(curr + i)
                seen.add(curr + i)
        return False
            
        
