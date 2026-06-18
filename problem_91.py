from unittest import TestCase

# old
# Subproblem: X(s, i, j) -> The number of ways string s starting at i inclusive can be interepreted
        # Relation: X(x, i, j) =  sum(X(s, i, k) * X(s, k, len(n)) for k in [1..len(n)]
        # Original Problem X(s, 0)
        # Base Case: if len s[i:] = 1, return 1
        # Base case: if len s[i:1] =2 and  it's greater than 26 return 1
        # Base case: if len s[i: ] = 2 and it's less than 25 return 2

class Solution:
    def numDecodings(self, s: str) -> int:
        return self.dp_top_down(s, 0, {})
        pass

    def dp_top_down(self, s, i, memo) -> int:
        t = (s, i)
        if t in memo:
            return memo[t]
        if i == len(s):
            return 1
        if s[i] == '0':
            return 0
        if i == len(s) - 1:
            return 1

        substring = s[i:i+2]
        c1 = 1 * self.dp_top_down(s, i + 1, memo)
        c2 = 0
        if int(substring) <= 26:
            c2 = 1 * self.dp_top_down(s, i + 2, memo)
        memo[t] = c1 + c2
        return memo[t]

        # Subproblem X(s, i) -> The number of ways it can be decoded from i onwards
        # original problem X(S, 0)
        # relation: if elememnt is >= 3, 1 + X(s, i+1)
        # relation if element is
        # Base case: if len

        # "121416"
        # "1" + "21416"
        # "12" +
        # "1" "2"
        # "1" "21"
        # "12" "1"
        # "614567"
        #


class T(TestCase):
    def setUp(self) -> None:
        self.cases = [
            # ('12', 2),
            # ('226', 3),
            # ('06', 0),
            # ('0', 0),
            # ('10', 1),
            # ('2101', 1),
            ('27', 1)
        ]
        self.s = Solution()

    def test_(self):
        for code, correct in self.cases:
            self.assertEqual(
                self.s.numDecodings(code),
                correct
            )

