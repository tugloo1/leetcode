from typing import List
from unittest import TestCase

class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        coins.sort()
        coins.reverse()
        return self.coin_dp(coins, 0, len(coins), amount)

    def coin_dp(self, coins, start, end, amount) -> int:
        # Subproblem X(amount) = Minimum number of coins needed to make
        # Base cases to do
        # Memoization to do
        if start == end:
            return -1
        if amount == 0:
            return 0

        global_coins_used = float('inf')
        for i in range(start, end):
            denomination = coins[i]
            if denomination > amount:
                continue
            running_amount = amount
            coins_used = 0
            if denomination == 1:
                global_coins_used = min(global_coins_used, amount)
                break
            while running_amount >= denomination:
                running_amount -= denomination
                coins_used += 1
                if running_amount > 0:
                    sub_coins_used = self.coin_dp(coins, i + 1, end, running_amount)
                    if sub_coins_used != -1:
                        global_coins_used = min(global_coins_used, coins_used + sub_coins_used)
                else:
                    global_coins_used = min(global_coins_used, coins_used)
        return global_coins_used if global_coins_used != float('inf') else -1



class T(TestCase):
    def setUp(self) -> None:
        self.s = Solution()
        self.cases = [
            # ([1, 2], 6, 3),
            ([1,2,5], 11, 3),
            ([3, 7], 12, 4),
            ([186,419,83,408], 6249, 20),
            ([2], 3, -1),
            ([1], 0, 0),
            ([1], 2, 2),

        ]

    def test_(self):
        for denominations, goal, correct in self.cases:
            self.assertEqual(
                self.s.coinChange(denominations, goal),
                correct
            )


