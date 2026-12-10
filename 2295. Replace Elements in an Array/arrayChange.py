from collections import defaultdict


class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        # Hash Table + Simulation: O(m + n) time, O(n) space, where m is the size of
        # operations and n is the size of nums

        positions = defaultdict(list)
        for i, num in enumerate(nums):
            positions[num].append(i)
        new_nums = nums.copy()
        for old, new in operations:
            for i in positions[old]:
                new_nums[i] = new
                positions[new].append(i)
            positions[old] = []
        return new_nums
