from typing import List
from unittest import TestCase

class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        return self.coin_dp(coins, amount, {})

    def coin_dp(self, coins, amount, memo) -> int:
        # Subproblem X(amount) = Minimum number of coins needed to make
        # Base cases to do
        # Memoization to do
        if amount in memo:
            return memo[amount]
        if amount == 0:
            memo[amount] = 0
            return 0

        global_coins_used = float('inf')
        for i in range(0, len(coins)):
            denomination = coins[i]
            if denomination > amount:
                continue
            coins_used = self.coin_dp(coins, amount - denomination, memo)
            if coins_used != -1:
                global_coins_used = min(global_coins_used, 1 + coins_used)

        memo[amount] = global_coins_used if global_coins_used != float('inf') else -1
        return memo[amount]



class T(TestCase):
    def setUp(self) -> None:
        self.s = Solution()
        self.cases = [
            ([1, 2], 6, 3),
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


