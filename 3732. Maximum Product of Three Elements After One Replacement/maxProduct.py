from typing import List


class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        # Greedy: O(n) time, O(1) space, where n
        # is the size of nums

        largest_abs_num = 0
        second_largest_abs_num = 0
        for num in nums:
            if abs(num) > abs(largest_abs_num):
                second_largest_abs_num = largest_abs_num
                largest_abs_num = num
            elif abs(num) > abs(second_largest_abs_num):
                second_largest_abs_num = num
        max_product = largest_abs_num * second_largest_abs_num
        if max_product < 0:
            max_product *= -(10**5)
        else:
            max_product *= 10**5
        return max_product
