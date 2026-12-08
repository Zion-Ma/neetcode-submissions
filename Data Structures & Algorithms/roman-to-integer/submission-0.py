class Solution:
    def romanToInt(self, s: str) -> int:
        num_table = {
            'I':1,
            'V':5,
            'X':10,
            'L':50,
            'C':100,
            'D':500,
            'M':1000
        }
        n = 0
        i = 0
        while i < len(s):
            if i + 1 < len(s) and num_table[s[i]] < num_table[s[i + 1]]:
                n += num_table[s[i + 1]] - num_table[s[i]]
                i += 2
            else:
                n += num_table[s[i]]
                i += 1
        return n