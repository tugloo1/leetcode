from typing import List
from unittest import TestCase

class Solution:
    def can_stringa_proceed_b(self, a, b) -> bool:
        # a is supposed to be shorter string
        if len(a) + 1 != len(b):
            return False
        used_one_skip = False
        i = 0
        for j in range(len(b)):
            if a[i] == b[j]:
                i += 1
                if i == len(a):
                    return True
            else:
                if used_one_skip:
                    return False
                used_one_skip = True

        return True



    def longestStrChain(self, words: List[str]) -> int:
        words.sort(key=lambda x:len(x))
        return self.dp_top_down(words)


    def dp_top_down(self, words) -> int:
        memo = {}
        j = len(words)
        n = len(words)


        def dp(i):
            if i in memo:
                return memo[i]
            if i >= n:
                return 0

            max_chain = 0
            curr_word = words[i]
            for k in range(i + 1, j):
                next_word = words[k]
                if not self.can_stringa_proceed_b(curr_word, next_word):
                    continue
                local_lsc = dp(k)
                max_chain = max(max_chain, local_lsc)
            memo[i] = 1 + max_chain
            return memo[i]

        return max(dp(i) for i in range(n))


    # 1) Sort the key
    # 2) Map this problem to LIS
        # Subproblem X(i) = LSC that contains the ith strine
        # Relation: X(i) = 1 +  max [ X(k)         i<k < j] where len(words[k]) == 1 + words[i]
        # Original Problem: X(0)
        # Base cases:

class T(TestCase):
    def setUp(self) -> None:
        self.s = Solution()
        self.cases = [
            (["a", "b"], 1),
            (["a", "ab"], 2),
            (["a", "cd"], 1),
            (["a", "b", "ba", "bca", "bda", "bdca"], 4),
            (["xbc","pcxbcf","xb","cxbc","pcxbc"], 5),
            (["ksqvsyq","ks","kss","czvh","zczpzvdhx","zczpzvh","zczpzvhx","zcpzvh","zczvh","gr","grukmj","ksqvsq","gruj","kssq","ksqsq","grukkmj","grukj","zczpzfvdhx","gru"], 7)
        ]

    def test_(self):
        for words, correct in self.cases:
            self.assertEqual(
                self.s.longestStrChain(words),
                correct
            )

