from math import lcm


class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        # Inclusion-Exclusion Principle + Binary Search: O(log(m))
        # time, O(1) space, where m is right - left

        lcm_ab = lcm(a, b)
        lcm_ac = lcm(a, c)
        lcm_bc = lcm(b, c)
        lcm_abc = lcm(a, b, c)

        def geq_n_ugly_numbers(x: int) -> int:
            ugly_numbers = (
                x // a
                + x // b
                + x // c
                - x // lcm_ab
                - x // lcm_ac
                - x // lcm_bc
                + x // lcm_abc
            )
            return ugly_numbers >= n

        left = 1
        right = n * min(a, b, c)
        while left < right:
            mid = left + (right - left) // 2
            if geq_n_ugly_numbers(mid):
                right = mid
            else:
                left = mid + 1
        return left
