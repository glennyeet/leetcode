class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        # String: O(n^2) time, O(n) space

        n = len(s)
        cur_word = ""
        for word in words:
            cur_word += word
            if len(cur_word) > n:
                return False
            elif cur_word == s:
                return True
        return False
