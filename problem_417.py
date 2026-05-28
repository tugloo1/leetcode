from typing import List

class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        rows, cols = len(heights), len(heights[0])
        output = [[set() for _ in range(cols)] for _ in range(rows)]

        ao_frontier, po_frontier = set(), set()
        for i in range(rows):
            for j in range(cols):
                if i == 0 or j == 0:
                    output[i][j].add('p')
                    po_frontier.add((i, j))
                if i == rows - 1 or j == cols - 1:
                    output[i][j].add('a')
                    ao_frontier.add((i, j))
        print(output)
        self.rev_water(output, heights, rows, cols, ao_frontier, 'a')
        self.rev_water(output, heights, rows, cols, po_frontier, 'p')
        print(output)
        to_return = []
        for i in range(rows):
            for j in range(cols):
                if output[i][j] == {'p', 'a'}:
                    to_return.append([i, j])
        return to_return

    @staticmethod
    def get_nei(r, c, rows, cols):
        output = []
        if r -1 >= 0:
            output.append((r-1, c))
        if r + 1 < rows:
            output.append((r+1, c))
        if c - 1 >= 0:
            output.append((r, c- 1))
        if c + 1 < cols:
            output.append((r, c + 1))
        return output

    def rev_water(self, output, heights, rows, cols, frontier, identifier):
        seen = frontier.copy()
        while frontier:
            new_frontier = set()
            for r, c in frontier:
                for nei in self.get_nei(r, c, rows, cols):
                    if nei not in seen and heights[r][c] <= heights[nei[0]][nei[1]]:
                        new_frontier.add(nei)
                        output[nei[0]][nei[1]].add(identifier)
            seen |= new_frontier
            frontier = new_frontier



if __name__ == '__main__':
    s = Solution()
    # print(s.pacificAtlantic([[1,2,2,3,5],[3,2,3,4,4],[2,4,5,3,1],[6,7,1,4,5],[5,1,1,2,4]]))
    print(s.pacificAtlantic([[2,1],[1,2]]))
