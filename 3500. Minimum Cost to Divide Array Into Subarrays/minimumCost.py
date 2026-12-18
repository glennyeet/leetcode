from typing import List


class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        # Prefix Sum + Bottom-Up DP: O(n^2) time, O(n) space

        n = len(nums)
        nums_prefix_sum = [0]
        cost_prefix_sum = [0]
        for i in range(n):
            nums_prefix_sum.append(nums_prefix_sum[-1] + nums[i])
            cost_prefix_sum.append(cost_prefix_sum[-1] + cost[i])
        dp = [float("inf")] * (n + 1)
        dp[0] = 0
        for i in range(1, n + 1):
            for j in range(i):
                dp[i] = min(
                    dp[i],
                    dp[j]
                    + nums_prefix_sum[i] * (cost_prefix_sum[i] - cost_prefix_sum[j])
                    + k * (cost_prefix_sum[n] - cost_prefix_sum[j]),
                )
        return dp[n]
