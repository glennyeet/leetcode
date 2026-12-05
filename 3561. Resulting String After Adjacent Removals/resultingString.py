class Solution:
    def resultingString(self, s: str) -> str:
        # Stack: O(n) time, O(n) space, where
        # n is the size of s

        stack = []
        for char in s:
            stack.append(char)
            if len(stack) == 1:
                continue
            char_a = ord(stack[-1])
            char_b = ord(stack[-2])
            if (
                abs(char_a - char_b) == 1
                or char_a == ord("a")
                and char_b == ord("z")
                or char_a == ord("z")
                and char_b == ord("a")
            ):
                stack.pop()
                stack.pop()
        res = "".join(stack)
        return res
