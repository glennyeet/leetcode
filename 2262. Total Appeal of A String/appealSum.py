class Solution:
    def appealSum(self, s: str) -> int:
        # Hash Table: O(n) time, O(1) space

        n = len(s)
        total_appeal = 0
        char_last_seen = {}
        for i, char in enumerate(s):
            if char in char_last_seen:
                left = i - char_last_seen[char]
            else:
                left = i + 1
            right = n - i
            total_appeal += left * right
            char_last_seen[char] = i
        return total_appeal
