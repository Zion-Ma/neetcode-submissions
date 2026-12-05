class Solution:
    def gcdOfStrings(self, str1: str, str2: str) -> str:
        m, n = len(str1), len(str2)
        if n > m:
            str1, str2 = str2, str1
            m, n = n, m
        i, j = 0, 0
        res = []
        while i < m and j < n and str1[i] == str2[j]:
            res.append(str2[j])
            i += 1
            j += 1
        if i < m and res and str1[i] != res[0]:
            return ''
        while res and (m % len(res) != 0 or n % len(res) != 0):
            res.pop()
        return ''.join(res)
