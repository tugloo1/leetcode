class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        a = {}
        for c in s:
            if c in a:
                a[c] += 1
            else:
                a[c] = 0
        b = {}
        for c in t:
            if c in b:
                b[c] += 1
            else:
                b[c] = 0
        return a == b
