class Solution:
    def addBinary(self, a: str, b: str) -> str:
        m, n = len(a), len(b)
        i, j = m - 1, n - 1
        carry = 0
        res = deque()
        while i >= 0 or j >= 0 or carry:
            print(carry)
            anum = int(a[i]) if i >= 0 else 0
            print(anum)
            bnum = int(b[j]) if j >= 0 else 0
            print(bnum)
            total = anum + bnum + carry
            print(total)
            curr = total % 2
            print(curr)
            carry = total // 2
            print(carry)
            res.appendleft(str(curr))
            i -= 1
            j -= 1
            print("----")
        return ''.join(res)

