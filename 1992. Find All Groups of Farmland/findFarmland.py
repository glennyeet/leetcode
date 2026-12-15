class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        # DFS: O(m * n) time, O(m * n) space

        m = len(land)
        n = len(land[0])
        visited = [[False] * n for _ in range(m)]
        directions = ((-1, 0), (0, 1), (1, 0), (0, -1))

        def dfs(i1: int, j1: int) -> list[int]:
            visited[i1][j1] = True
            min_i = i1
            min_j = j1
            max_i = i1
            max_j = j1
            for di, dj in directions:
                i2 = i1 + di
                j2 = j1 + dj
                if 0 <= i2 < m and 0 <= j2 < n and not visited[i2][j2] and land[i2][j2]:
                    r1, c1, r2, c2 = dfs(i2, j2)
                    min_i = min(min_i, r1)
                    min_j = min(min_j, c1)
                    max_i = max(max_i, r2)
                    max_j = max(max_j, c2)
            return [min_i, min_j, max_i, max_j]

        farmland = []
        for i in range(m):
            for j in range(n):
                if not visited[i][j] and land[i][j]:
                    farmland.append(dfs(i, j))
        return farmland
