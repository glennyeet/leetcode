from collections import Counter


class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        # Hash Table: O(n) time, O(n) space

        string_counter = Counter(arr)
        cur_k = 0
        for string, count in string_counter.items():
            if count == 1:
                cur_k += 1
            if cur_k == k:
                return string
        return ""
