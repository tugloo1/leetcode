from unittest import TestCase
from typing import List


class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        # Subproblem: X(i, j) = Whether or not it can be segmented using wordDict
        n = len(s)
        wordset = set(wordDict)
        memo = {}
        def dp(i, j) -> bool:
            t = (i, j)
            if t in memo: return memo[t]
            # Basecase if i or j goes out of bound
            for k in range(i, j):
                first = s[i:k+1]
                if first in wordset and dp(k+1, j):
                    memo[t] = True
                    return True
            memo[t] = False
            return False
        return dp(0, n)
    #     return self.dp_top_down(s, 0, len(s), set(wordDict), {})
    #
    # def dp_top_down(self, s, i, j, wordDict, memo) -> bool:
    #     t = (i, j)
    #     if t in memo:
    #         return memo[t]
    #     if i == j:
    #         return False
    #     if s[i:j] in wordDict:
    #         memo[t] = True
    #         return True
    #     for k in range(i + 1, j):
    #         left = self.dp_top_down(s, i, k, wordDict, memo)
    #         right = self.dp_top_down(s, k, j, wordDict, memo)
    #         if left and right:
    #             memo[t] = True
    #             break
    #     else:
    #         memo[t] = False
    #     return memo[t]


class T(TestCase):
    def setUp(self) -> None:
        self.s = Solution()
        self.cases = [
            ('leetcode', ["leet", "code"], True),
            ('applepenapple', ['apple', 'pen'], True),
            ('catsandog', ["cats","dog","sand","and","cat"], False)
        ]

    def test_(self):
        for s, wordDict, answer in self.cases:
            self.assertEqual(
                self.s.wordBreak(s, wordDict),
                answer,
                msg = f'Wrong answer for {s} + {str(wordDict)}'
            )