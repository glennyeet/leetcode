from typing import List


class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        # Bottom-Up DP + Bitmask: O(2^n * n) time, O(2^n) space

        parent = [0] * n
        for u, node in edges:
            parent[node] |= 1 << u
        max_profit = [-1] * (1 << n)
        max_profit[0] = 0
        for bitmask in range(1 << n):
            if max_profit[bitmask] < 0:
                continue
            position = bin(bitmask).count("1") + 1
            for node in range(n):
                if not bitmask >> node & 1 and parent[node] & bitmask == parent[node]:
                    new_bitmask = bitmask | 1 << node
                    profit = max_profit[bitmask] + score[node] * position
                    if profit > max_profit[new_bitmask]:
                        max_profit[new_bitmask] = profit
        return max_profit[-1]
