class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        # Greedy: O(n) time, O(1) space, where n
        # is the size of s

        letters_counter = [0] * 26
        for char in s:
            letters_counter[ord(char) - ord("a")] += 1
        letters_counter.sort(reverse=True)
        distinct_letters = len(letters_counter)
        min_deletions = 0
        while distinct_letters > k:
            min_deletions += letters_counter.pop()
            distinct_letters -= 1
        return min_deletions
