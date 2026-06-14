from unittest import TestCase


class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        memo = {}
        return self.dp_top_down(memo, text1, text2, 0, 0)
        pass


    def dp_top_down(self, memo, text1, text2, i, j):
        if (i, j) in memo:
            return memo[(i, j)]
        if i >= len(text1) or j >= len(text2):
            memo[(i, j)] = 0
            return 0
        if text1[i] == text2[j]:
            memo[(i, j)] = 1 + self.dp_top_down(memo, text1, text2, i+1, j+1)
        else:
            c1 = self.dp_top_down(memo, text1, text2, i+1, j)
            c2 = self.dp_top_down(memo, text1, text2, i, j + 1)
            memo[(i,j)] = max(c1, c2)

        return memo[(i, j)]

    def dp_bottom_up(self, text1, text2):
        m, n = len(text1), len(text2)
        # Create a table of size (m+1) x (n+1)
        dp = [[0] * (n + 1) for _ in range(m + 1)]

        # Fill the table bottom-up
        for i in range(1, m + 1):
            for j in range(1, n + 1):
                if text1[i - 1] == text2[j - 1]:
                    dp[i][j] = dp[i - 1][j - 1] + 1
                else:
                    dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

        return dp[m][n]

class T(TestCase):
    def setUp(self) -> None:
        self.s = Solution()
        self.cases = [
        ('abcde', 'ace', 3, 'ace'),
        ('abc', 'def', 0, ''),
        ('heiroglyphology', 'michaelangelo', 5, 'hello'),
        ]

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
