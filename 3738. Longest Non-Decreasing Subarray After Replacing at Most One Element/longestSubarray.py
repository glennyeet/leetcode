from typing import List


class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        # Bottom-Up DP: O(n) time, O(n) space

        n = len(nums)
        max_subarray = 0
        dp = [1] * n
        for i in range(1, n):
            if nums[i] >= nums[i - 1]:
                dp[i] = dp[i - 1] + 1
        for i in reversed(range(n)):
            max_subarray = max(max_subarray, dp[i])
            streak_start = i - dp[i] + 1
            if 1 < streak_start < n and nums[streak_start - 2] <= nums[streak_start]:
                max_subarray = max(max_subarray, dp[streak_start - 1] + dp[i])
            if (
                1 <= streak_start < n - 1
                and nums[streak_start - 1] <= nums[streak_start + 1]
            ):
                max_subarray = max(max_subarray, dp[streak_start - 1] + dp[i])
            if streak_start > 0:
                max_subarray = max(max_subarray, dp[i] + 1)
            if i - 1 >= 0:
                max_subarray = max(max_subarray, dp[i - 1] + 1)
        return max_subarray
