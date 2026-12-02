from unittest import TestCase


class Solution:
    def one_bit_diff(self, val1, val2):
        x = val1 ^ val2
        return x != 0 and (x & (x - 1)) == 0

    def grayCode(self, n: int) -> list[int]:
        output = [0]
        available = {i for i in range(1, 2**n)} # Runtime: O(2**n)

        def bt():
            if len(output) == 2**n:
                if self.one_bit_diff(output[-1], output[0]):
                    return output
                else:
                    return None
            else:
                order = [bit for bit in available if self.one_bit_diff(bit, output[-1])]
                if not order:
                    return None
                for bit in order:
                    available.remove(bit)
                    output.append(bit)
                    potential_solution = bt()
                    if potential_solution:
                        return potential_solution
                    output.pop(-1)
                    available.add(bit)

        return bt()

class Test(TestCase):
    def setUp(self):
        self.s = Solution()

    def test(self):
        self.assertEqual(self.s.grayCode(2), [0, 1, 3, 2])