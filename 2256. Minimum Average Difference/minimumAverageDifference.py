class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        # Prefix Sum: O(n) time, O(n) space

        n = len(nums)
        prefix_sums = [0]
        for num in nums:
            prefix_sums.append(prefix_sums[-1] + num)
        min_avg_diff = float("inf")
        min_avg_diff_index = None
        for i in range(n):
            first_avg = prefix_sums[i + 1] // (i + 1)
            if i == n - 1:
                last_avg = 0
            else:
                last_avg = (prefix_sums[-1] - prefix_sums[i + 1]) // (n - i - 1)
            abs_diff = abs(first_avg - last_avg)
            if abs_diff < min_avg_diff:
                min_avg_diff = abs_diff
                min_avg_diff_index = i
        return min_avg_diff_index
