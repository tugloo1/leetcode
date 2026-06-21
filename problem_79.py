from typing import List, Tuple
from unittest import TestCase

class Solution:
    def find_nodes_with_letter(self, board, word) -> List[Tuple[int, int]]:
        nodes = []
        rows, cols = len(board), len(board[0])
        for i in range(rows):
            for j in range(cols):
                if board[i][j] == word:
                    nodes.append((i, j))
        return nodes

    def neighbors(self, board, node, target_char) -> Tuple[int, int]:
        rows, cols = len(board), len(board[0])
        i, j = node
        pos = [(i+1, j), (i-1, j), (i, j+1), (i, j- 1)]
        o = []
        for k, l in pos:
            if 0 <= k < rows and 0 <= l < cols and board[k][l] == target_char:
                o.append((k, l))
        return o

    def dfs_from_node(self, board, word, node: Tuple[int, int]):
        n = len(word)
        # Backtracking approach.
        # 1) Get all the neibhors of letter in word,
        # Check if any neibhor corresponds to next letter in word, if not, return False
        # Add all neighbors to stack
        path = [node]
        path_set = {node}

        def dfs(node):
            if len(path) == n:
                return True
            target_char = word[len(path)]
            neighbors = self.neighbors(board, node, target_char)
            neighbors = [n for n in neighbors if n not in path_set]
            if neighbors == []:
                return False
            for n_i, n_j in neighbors:
                nei_node = (n_i, n_j)
                # adding
                path.append(nei_node)
                path_set.add(nei_node)

                # DFS
                if dfs(nei_node):
                    return True

                # Removal
                path.pop(-1)
                path_set.remove(nei_node)
                # pass
            return False

        return dfs(node)

    def exist(self, board: List[List[str]], word: str) -> bool:
        # Get all the nodes that have word[0]
        # DFS from each of those nodes and if you find the word, return True
        pot_nodes = self.find_nodes_with_letter(board, word[0])
        for node in pot_nodes:
            check = self.dfs_from_node(board, word, node)
            if check:
                return True
        return False


class T(TestCase):
    def setUp(self):
        self.cases = [
            ([["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]], 'ABCCED', True),
            ([["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]], 'SEE', True),
            ([["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]], 'ABCB', False),
            ([["a"]], 'a', True),
            ([["a"]], 'b', False)
        ]
        self.s = Solution()

    def test_(self):
        for board, word, correct in self.cases:
            self.assertEqual(self.s.exist(board, word), correct)