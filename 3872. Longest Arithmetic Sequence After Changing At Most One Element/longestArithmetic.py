from functools import cache
from typing import List


class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        # Top-Down DP: O(n) time, O(n) space

        n = len(nums)

        def get_max_arithmetic_subarray(nums: list[int]) -> int:
            @cache
            def dp(i: int, delta: int, can_replace: bool) -> int:
                if i == n:
                    return n
                max_subarray = 0
                if can_replace:
                    if i + 2 < n and nums[i] + delta * 2 == nums[i + 2]:
                        max_subarray = max(max_subarray, dp(i + 2, delta, False) + 2)
                    elif i + 1 < n:
                        max_subarray = max(max_subarray, 1)
                if i + 1 < n and nums[i] + delta == nums[i + 1]:
                    max_subarray = max(max_subarray, dp(i + 1, delta, can_replace) + 1)
                return max_subarray

            max_subarray = 0
            for i in range(n - 1):
                max_subarray = max(max_subarray, dp(i, nums[i + 1] - nums[i], True))
            dp.cache_clear()
            max_subarray += 1
            return max_subarray

        return max(
            get_max_arithmetic_subarray(nums), get_max_arithmetic_subarray(nums[::-1])
        )
