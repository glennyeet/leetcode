class Solution:
    def secondHighest(self, s: str) -> int:
        # Hash Table: O(n) time, O(1) space

        n = len(s)
        if n < 2:
            return -1
        digits = set()
        for char in s:
            if char.isdigit():
                digits.add(int(char))
        digits = sorted(digits)
        if len(digits) < 2:
            return -1
        return digits[-2]
