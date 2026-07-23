import heapq
from typing import List


class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        # Approach: Convert times to graph
        graph = {}
        for time in times:  # (|E|)
            u, v, w = time[0], time[1], time[2]
            if u not in graph:
                graph[u] = {v: w}
            else:
                graph[u][v] = w

        if k not in graph:
            return -1
        h = []
        seen = set()
        costs = {}
        heapq.heappush(h, (0, k))

        while len(h) > 0:
            w, node = heapq.heappop(h)
            if node in seen:
                continue
            seen.add(node)
            costs[node] = w
            if node not in graph:
                continue
            # Get all of its neighbors add it to heap
            for v in graph[node]:
                if v in seen:
                    continue
                fw = graph[node][v] # frontier weight
                heapq.heappush(h, (w + fw, v))

        # Runtime: Adding every every

        if len(seen) != n:
            return -1

        return max(costs.values())




        # Use a heap and initialize
        # See which nodes are reachable. If you can reach all of them


if __name__ == '__main__':
    print(Solution().networkDelayTime([[2, 1, 1],[2, 3 , 1],[3,4,1]], 4, 2))
    print(Solution().networkDelayTime([[1, 2, 1]], 2, 2))
