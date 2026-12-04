class Solution:
    def maxTurbulenceSize(self, arr: List[int]) -> int:
        res = 1
        l = 0
        prev = ''
        for r in range(1, len(arr)):
            if arr[r] > arr[r - 1] and prev != '>':
                res = max(res, r - l + 1)
                prev = '>'
            elif arr[r] < arr[r - 1] and prev != '<':
                res = max(res, r - l + 1)
                prev = '<'
            else:
                if arr[r] == arr[r - 1]:
                    l = r
                    prev = ''
                else:
                    l = r - 1
        return res