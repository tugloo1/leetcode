from typing import List, Tuple, Set
from unittest import TestCase

class Solution:
    def find_all_starting_nodes(self, board, ch):
        r = len(board)
        c = len(board[0])
        for i in range(r):
            for j in range(c):
                if board[i][j] == ch:
                    yield i, j

    def get_neis(self, node: Tuple[int, int], r , c, target_char: str, board, path_set: Set[str]):
        # r, c -> number of rows and cols in graph
        i, j = node
        neis = [(i+1, j), (i - 1, j), (i, j + 1), (i, j - 1)]
        o = []
        for nei in neis:
            k, l = nei
            if  0 <= k < r and 0 <= l < c and board[k][l] == target_char and nei not in path_set:
                o.append(nei)
        return o

    def check_for_word(self, board, word, starting_node: Tuple[int, int]) -> bool:
        r, c = len(board), len(board[0])

        w = len(word)
        path = [starting_node]
        path_set = {starting_node}

        def dfs(node) -> bool:
            if len(path) == w:
                return True

            target_char = word[len(path)] # TODO: Trace to make sure this is right
            neis = self.get_neis(node, r, c, target_char, board, path_set)
            if not neis:
                return False
            for nei in neis:
                path.append(nei)
                path_set.add(nei)

                o = dfs(nei)
                if o:
                    return True

                path.pop(-1)
                path_set.remove(nei)
            return False

        return dfs(starting_node)

    def exist(self, board: List[List[str]], word: str) -> bool:
        # Approach:
        #   Find all the nodes from which you can start out at: Big Oh(rows*cols)
        #   From each node, do a DFS while tracking if you can reach for the word
        # If found, return True else False if never found. 4 ^ w where w is |word|
        for starting_node in self.find_all_starting_nodes(board, word[0]):
            check = self.check_for_word(board, word, starting_node)
            if check: return True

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