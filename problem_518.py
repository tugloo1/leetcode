from unittest import TestCase
from typing import List

class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        coins.sort()
        return self.top_down_dp(amount, coins)

    def top_down_dp(self, amount, coins):
        memo = {}

        def dp(amount):
            # X(i) = The number of combinations (order does not matter) for a given amount we can make with coins
            # Recurrence: X(i) = sum[ dp(amount - coin) for all coin that is less than amount]
            # amount = 5, coins = [1, 2, 5]
            # X(5 - 5) + X(5 - 2) +    X(5- 1)
            #             X(1) + X(2)   + X(4-1) + X(4-2)
            # [5, 2 + 2 + 1, 2 + 1 + 1 + ,  1 + 1 + 2 + 1, 1 + 1 + 2 + 1

        return dp(amount)


    def bottom_up_dp(self, amount, coins):
        dp = [[0]*len(coins) for _ in range(0, amount + 1)]
        dp[0] = [1] * len(coins)

        for loc_amount in range(1, amount + 1):
            for i, coin in enumerate(coins):
                if coin <= loc_amount:
                    dp[loc_amount][i] = dp[loc_amount - coin][i]


        # dp[a][b] = The number of combinations possible if I were only allowed to only use coin b as max.
        return sum(dp[-1])

        '''
            1   2   5
        0   1   1   1
        1   1   0   0
        2   1   1  0
        3   1   1   0
        4           0    2 +2, 2 + 1
        5
        
        '''


        #    coin1, coin2, coin3, coin4... coin n
        # 1    1        0     0     0     0    0
        # 2
        # 3
        # 4
        # 5
        # 6
        # .
        # n
        #


class T(TestCase):
    def setUp(self) -> None:
        self.s = Solution()
        self.cases = [
            (5, [1, 2, 5], 1)
        ]

    def test_(self):
        for amount, coins, correct in self.cases:
            self.assertEqual(self.s.top_down_dp(amount, coins), correct)
