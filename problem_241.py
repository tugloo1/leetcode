
from typing import List, Set
from unittest import TestCase
import operator

ops = {
    '+': operator.add,
    '-': operator.sub,
    '*': operator.mul,
    '/': operator.truediv,
}

class Solution:
    def diffWaysToCompute(self, expression: str) -> List[int]:
        exp_list = []
        i = 0
        while i < len(expression):
            if expression[i].isdigit():
                j = i
                while j < len(expression) and expression[j].isdigit():
                    j += 1
                exp_list.append(int(expression[i:j]))
                i = j
            else:
                exp_list.append(expression[i])
                i += 1
        raw = self.top_down_dp(exp_list, 0, len(exp_list), {})
        raw.sort()
        return raw

    def top_down_dp(self, expression, i, j, memo) -> List[int]:
        t = (i, j)
        if t in memo:
            return memo[t]
        if j == i + 1:
            return [expression[i]]
        # Choose an operator (k0, k1... k n-1) and then evaluate everything to the left of that operator
        # Evaluate everything to the right of the operator
        # Cross operator with those ranges
        results = []
        for k in range(i+1, j, 2): # [i, j)
            range_left = self.top_down_dp(expression, i, k, memo)
            range_right = self.top_down_dp(expression, k+1, j, memo)
            operation = ops[expression[k]]
            result = [operation(a, b) for a in range_left for b in range_right]
            results += result
        memo[t] = results
        return results


class T(TestCase):
    def setUp(self) -> None:
        self.s = Solution()
        self.cases = [
            # ([2, "-", 1, "-", 1], [0,2]),
            ("2-1-1", [0,2]),
            ("2*3-4*5", [-34,-14,-10,-10,10])
        ]

    def test_dp_top_down(self):
        for case in self.cases:
            self.assertEqual(self.s.diffWaysToCompute(case[0]), case[1])
