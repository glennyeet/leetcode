from bisect import bisect_left
from collections import defaultdict


class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        # Bottom-up DP + Binary Search: O(n * log(m)) time, O(n + m)
        # space, where n is the size of s

        m = len(t)
        t_indices = defaultdict(list)
        for i, char in enumerate(t):
            t_indices[char].append(i)
        dp1 = [0]
        dp2 = [0]
        for char in s:
            j = bisect_left(t_indices[char], dp2[-1])
            if j < len(t_indices[char]):
                dp2.append(min(dp1[-1] + 1, t_indices[char][j] + 1))
            else:
                dp2.append(dp1[-1] + 1)
            k = bisect_left(t_indices[char], dp1[-1])
            if k < len(t_indices[char]):
                dp1.append(t_indices[char][k] + 1)
            else:
                dp1.append(float("inf"))
        if dp1[-1] <= m or dp2[-1] <= m:
            return True
        return False
