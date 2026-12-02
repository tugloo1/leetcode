from typing import List
from unittest import TestCase

'''
You are given an integer array coins representing coins of different denominations and an integer amount representing a total amount of money.

Return the fewest number of coins that you need to make up that amount. If that amount of money cannot be made up by any combination of the coins, return -1.

You may assume that you have an infinite number of each kind of coin.

'''

class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        coins.sort()
        return self.coin_dp(coins, amount)

    def coin_dp(self, coins: List[int], amount) -> int:
        # X(amount, coins): Minimum number of coins needed to make that amount
        # Base case: if amount < coins[0]: return -1
        memo = {}

        def top_down_dp(amount):
            if amount in memo:
                return memo[amount]
            if amount == 0:
                return 0
            min_coins = float('inf')
            for coin in coins:
                if coin > amount:
                    continue
                coins_used = top_down_dp(amount - coin)
                if coins_used != -1:
                    min_coins = min(min_coins, 1 + coins_used)
            memo[amount] = min_coins if min_coins != float('inf') else -1
            return memo[amount]

        def bottom_up_dp(amount):
            dp = [0] * (amount + 1)
            for a in range(1, amount+1):
                min_coins = float('inf')
                for denomination in coins:
                    if denomination <= a:
                        coins_used = dp[a - denomination]
                        if coins_used != -1:
                            min_coins = min(min_coins,  1 + coins_used)
                dp[a] = min_coins if min_coins != float('inf') else -1

            return dp[amount]

        output = bottom_up_dp(amount)
        return output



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



def fn(notification, k): # k's length will be [3,100]
    if len(notification) <= k:
        return notification
    msgs = notification.split(' ')
    k -= 3
    output = ''
    for msg in msgs:
        frontier = len(msg) + 1
        if frontier <= k:
            output = output + msg + ' '
            k -= frontier
        else:
            output = output + '...'
            break
    return output