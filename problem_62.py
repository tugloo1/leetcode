
class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        return self.dp_top_down(m - 1, n - 1, {})
        pass

    def dp_top_down(self, i, j, memo) -> int:
        # X(i, j) = The number of ways to get to (i, j)
        # Recurrence/relation X(i, j) = X_left(i-1, j) + X_up(j-1), opposite of right and down

        # Base case: if i == 0 or j == 0: return 1
        if (i, j) in memo: return memo[(i, j)]
        if i == 0 or j == 0:
            return 1
        memo[(i, j)] = self.dp_top_down(i - 1, j, memo) + self.dp_top_down(i, j - 1, memo)
        return memo[(i, j)]
    