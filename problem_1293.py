from typing import List
from queue import Queue

class Solution:
    def shortestPath(self, grid: List[List[int]], k: int) -> int:
        q = Queue()
        r = len(grid)
        c = len(grid[0])
        q.put((0, 0, k, 0))
        visited = set()
        while not q.empty():
            i, j, k_remainder, steps = q.get()
            if k_remainder < 0:
                continue
            if i == r -1 and j == c - 1:
                return steps
            if (i, j, k_remainder) in visited:
                continue
            visited.add((i, j, k_remainder))
            neis = [(i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)]
            for n_i, n_l in neis:
                if 0 <= n_i < r and 0 <= n_l < c:
                    obstacle = grid[n_i][n_l] == 1
                    if obstacle:
                        frontier = (n_i, n_l, k_remainder - 1, steps + 1)
                    else:
                        frontier = (n_i, n_l, k_remainder, steps + 1)
                    if (frontier[0], frontier[1], frontier[2]) not in visited:
                        q.put(frontier)
        return -1


if __name__ == '__main__':
    s = Solution()
    print(s.shortestPath([[0,0,0],[1,1,0],[0,0,0],[0,1,1],[0,0,0]], 1))
    print(s.shortestPath([[0,1,1],[1,1,1],[1,0,0]], 1))
