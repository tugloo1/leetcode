from typing import List
from unittest import TestCase

class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:

        start_index, end_index = 0, 0
        gas_in_tank = 0
        enveloped = 0
        while enveloped < len(gas):
            net_gain = gas[end_index] - cost[end_index]
            if gas_in_tank + net_gain >= 0:
                gas_in_tank += net_gain
                end_index += 1
            else:
                start_index -= 1
                gas_in_tank += gas[start_index] - cost[start_index]
            enveloped += 1
        if gas_in_tank >= 0:
            return start_index % len(gas)
        else:
            return -1


class TestCases(TestCase):
    def test_one(self):
        self.assertEqual(3, Solution().canCompleteCircuit([1,2,3,4,5], [3,4,5,1,2]))

    def test_two(self):
        self.assertEqual(-1, Solution().canCompleteCircuit([3, 3, 4], [3, 4, 4]))