from unittest import TestCase


class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        memo = {}
        return self.dp_top_down(memo, text1, text2, 0, 0)
        pass


    def dp_top_down(self, memo, text1, text2, i, j):
        # X(i , j) = Longest common subsequence for text1 starting at  and text2 starting at j
        # Base case: if i > text1, or j > |text2| return 0
        # Case1: test1[i] == text2[j]
        # Case2: max (X[i+1, j], X[i, j+1])
        t = (i, j)
        if t in memo:
            return memo[t]
        if i >= len(text1) or j >= len(text2):
            memo[t] = 0
            return memo[t]
        if text1[i] == text2[j]:
            return 1 + self.dp_top_down(memo, text1, text2, i + 1, j + 1)
        else:
            c1 = self.dp_top_down(memo, text1, text2, i + 1, j)
            c2 = self.dp_top_down(memo, text1, text2, i, j + 1)
        memo[t] = max(c1, c2)
        return memo[t]

    def dp_bottom_up(self, text1, text2):

        n = len(text1)
        m = len(text2)
        dp = [[0]* (m+1) for _ in range(n+1)]

        for i in reversed(range(n)):
            for j in reversed(range(m)):
                if text1[i] == text2[j]:
                    dp[i][j] = 1 + dp[i+1][j+1]
                else:
                    dp[i][j] = max(dp[i][j+1], dp[i+1][j])
        return dp[0][0]

class T(TestCase):
    def setUp(self) -> None:
        self.s = Solution()
        self.cases = [
        ('abcde', 'ace', 3, 'ace'),
        ('abc', 'def', 0, ''),
        ('heiroglyphology', 'michaelangelo', 5, 'hello'),
        ]

    def test_dp(self):
        for case in self.cases:
            self.assertEqual(
                self.s.longestCommonSubsequence(case[0], case[1]),
                case[2]
            )

    def test_dp_top_down(self):
        for case in self.cases:
            self.assertEqual(
                self.s.dp_top_down({}, case[0], case[1], 0, 0),
                case[2]
            )

    def test_dp_bottom_up(self):
        for case in self.cases:
            self.assertEqual(
                self.s.dp_bottom_up(case[0], case[1]),
                case[2]
            )
