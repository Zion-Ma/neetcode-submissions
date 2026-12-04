class Solution:
    def maxTurbulenceSize(self, arr: List[int]) -> int:
        res = 1
        l = 0
        sign = ''
        for r in range(1, len(arr)):
            if arr[r] > arr[r - 1] and sign != '<':
                res = max(res, r - l + 1)
                sign = '<'
            elif arr[r] < arr[r - 1] and sign != '>':
                res = max(res, r - l + 1)
                sign = '>'
            else:
                if arr[r] == arr[r - 1]:
                    l = r
                    sign = ''
                else:
                    l = r - 1
        return res