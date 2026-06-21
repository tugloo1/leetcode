from unittest import TestCase
from typing import List

class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        coins.sort()
        return self.top_down_dp(amount, coins)

    def top_down_dp(self, amount, coins):
        # X(amount, max_coin): The number of combinations using coins when you're allowed to use only the max coin
        # Recurrence: for coin [1..max_coin] where I can subtract coin from amount and still get back number of combinations, sum all of them
        # If amount == 0: return 1 #
        # Big Oh(amount * len(coins) * len(coins))
        # X(5, 5) = X(0, 5) + [ X(3, 2)                    ] + X(4, 1)
        #            1 (5).   [X(1, 2) +           X(2, 1)  ] + X(3, 1)
        #             1 (5)     2 +1 + 1 + 1,         2 + 2+ 1+ 1          1(1 + 1 + 1 + 1 + 1)
        memo = {}
        n = len(coins)

        def dp(amount, max_coin):
            t = (amount, max_coin)
            if t in memo:
                return memo[t]
            if amount == 0: return 1
            total = 0
            for i in range(0, n):
                denomination = coins[i]
                if denomination > max_coin:
                    break
                if denomination <= amount:
                    total += dp(amount - denomination, denomination)

            memo[t] = total
            return total

        return dp(amount, coins[-1])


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
            self.assertEqual(self.s.bottom_up_dp(amount, coins), correct)
