# Approach. sort candidates from smallest to largest
# n = 0, it will represent the index from which which are allowed to look forward (inclusive)
# DO A DFS approach with subtracting the nth number

class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        candidates.sort()
        solution = []
        stack = []

        def backtrack(t:int, n:int):
            for frontier in candidates[n:]:
                new_t = t - frontier
                if new_t == 0:
                    stack.append(frontier)
                    solution.append(stack[:])
                    stack.pop()
                    break # No point in going in any further
                elif new_t < 0:
                    # Since we have sorted, no point in going any further
                    break
                else:
                    stack.append(frontier)
                    backtrack(new_t, n)
                    stack.pop()
                n = n + 1

        backtrack(target, 0)
        return solution
