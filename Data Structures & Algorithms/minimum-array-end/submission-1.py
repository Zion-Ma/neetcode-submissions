class Solution:
    def minEnd(self, n: int, x: int) -> int:
        res, m, bit = x, n - 1, 1
        while m:
            if x & bit == 0:
                if m & 1:
                    res |= bit
                m >>= 1
            bit <<= 1
        return res