class Solution:
    def replaceDigits(self, s: str) -> str:
        # String: O(n) time, O(n) space

        n = len(s)

        def shift(c: str, x: int) -> str:
            return chr(ord(c) + x)

        shifted_str = list(s)
        for i in range(1, n, 2):
            shifted_str[i] = shift(s[i - 1], int(s[i]))
        shifted_str = "".join(shifted_str)
        return shifted_str
