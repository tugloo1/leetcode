import heapq
from typing import List


class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        graph = {}
        for edge in times:
            s, t, time = edge[0], edge[1], edge[2]
            if s not in graph:
                graph[s] = {t: time}
            else:
                graph[s][t] = time
        print(graph)

        seen = {k}
        A = {k: 0}
        heap = []
        # if k not in graph:
        #     return -1
        for target, time in graph[k].items():
            heapq.heappush(heap, (time, target))
        while len(heap) > 0:
            time, node = heapq.heappop(heap)
            if node in seen:
                continue
            if node not in graph:
                continue
            A[node] = time
            seen.add(node)
            for target, frontier_time in graph[node].items():
                if target not in seen:
                    heapq.heappush(heap, (time + frontier_time, target))
        if len(seen) == n:
            return max(A.values())
        else:
            return -1


if __name__ == '__main__':
    print(Solution().networkDelayTime([[2, 1, 1],[2, 3 , 1],[3,4,1]], 4, 2))
    print(Solution().networkDelayTime([[1, 2, 1]], 2, 2))
