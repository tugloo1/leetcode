from typing import List

class Solution:
    def main_solution(self, sorted_coins: List[int], amount:int) -> int:
        if amount == 0: return 0
        if len(sorted_coins) == 1:
            if amount % sorted_coins[0] == 0:
                return amount // sorted_coins[0]
            else:
                return -1
        biggest_coin = sorted_coins[-1]
        coins_used_1 = amount // biggest_coin
        amount_leftover = amount - coins_used_1 * biggest_coin
        remaining_coins = sorted_coins[:-1]
        if remaining_coins == []:
            if amount_leftover == 0:
                return coins_used_1
            else:
                return -1
        s1 = self.coinChange(sorted_coins[:-1], amount_leftover)
        if s1 != -1:
            s1 += coins_used_1
        s2 = self.coinChange(sorted_coins[:-1], amount)
        if s1 == -1 or s2 == -1:
            return max(s1, s2)
        else:
            return min(s1, s2)

    def coinChange(self, coins: List[int], amount: int) -> int:
        coins.sort()
        return self.main_solution(coins, amount)



if __name__ == '__main__':
    s = Solution()
    # # print(s.coinChange([1,2,5], 11))
    # print(s.coinChange([3, 7], 12))
    print(s.coinChange([186,419,83,408], 6249))
    # print(s.coinChange([2], 3))
    # print(s.coinChange([1], 0))
    # print(s.coinChange([1], 2))

