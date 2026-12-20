class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        # Enumeration: O(n^2) time, O(1) space

        n = len(nums)
        range_sum = 0
        for i in range(n):
            min_num = nums[i]
            max_num = nums[i]
            for j in range(i, n):
                min_num = min(min_num, nums[j])
                max_num = max(max_num, nums[j])
                range_sum += max_num - min_num
        return range_sum
