class Solution:
    def addBinary(self, a: str, b: str) -> str:
        m, n = len(a), len(b)
        i, j = m - 1, n - 1
        carry = 0
        res = []
        while i >= 0 or j >= 0 or carry:
            anum = int(a[i]) if i >= 0 else 0
            bnum = int(b[j]) if j >= 0 else 0
            total = anum + bnum + carry
            curr = total % 2
            carry = total // 2
            res.append(str(curr))
            i -= 1
            j -= 1
        return ''.join(reversed(res))

