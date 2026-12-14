class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        # Bottom-up DP: O(m * n) time, O(m + n) space

        m = len(grid)
        n = len(grid[0])

        def count_fertile_pyramidal_plots(grid: list[list[int]]) -> int:
            left_half = [[0] * n for _ in range(m)]
            for i in range(1, m):
                for j in range(1, n):
                    if grid[i][j] == 1 and grid[i - 1][j] == 1 and grid[i][j - 1] == 1:
                        left_half[i][j] = (
                            min(left_half[i - 1][j], left_half[i][j - 1]) + 1
                        )
            right_half = [[0] * n for _ in range(m)]
            for i in range(1, m):
                for j in reversed(range(n - 1)):
                    if grid[i][j] == 1 and grid[i - 1][j] == 1 and grid[i][j + 1] == 1:
                        right_half[i][j] = (
                            min(right_half[i - 1][j], right_half[i][j + 1]) + 1
                        )
            count = 0
            for i in range(m):
                for j in range(n):
                    count += min(left_half[i][j], right_half[i][j])
            return count

        total_plots = count_fertile_pyramidal_plots(
            grid
        ) + count_fertile_pyramidal_plots(grid[::-1])
        return total_plots
