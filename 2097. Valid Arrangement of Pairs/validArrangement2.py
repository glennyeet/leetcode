from collections import deque, Counter, defaultdict


class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        # Hierholzer's Algorithm: O(v + e) time, O(v + e) space, where v
        # is the number of unique values in pairs and e is the size of
        # pairs

        out_degrees = Counter()
        in_degrees = Counter()
        adj_list = defaultdict(list)
        for start, end in pairs:
            out_degrees[start] += 1
            in_degrees[end] += 1
            adj_list[start].append(end)
        path = deque()

        def dfs(u: int) -> None:
            while out_degrees[u] != 0:
                v = adj_list[u].pop()
                out_degrees[u] -= 1
                dfs(v)
            path.appendleft(u)

        start_node = None
        for u in out_degrees:
            if out_degrees[u] - in_degrees[u] == 1:
                start_node = u
                break
            if out_degrees[u] > 0:
                start_node = u
        dfs(start_node)
        arrangement = []
        path = list(path)
        for i in range(len(path) - 1):
            arrangement.append([path[i], path[i + 1]])
        return arrangement
