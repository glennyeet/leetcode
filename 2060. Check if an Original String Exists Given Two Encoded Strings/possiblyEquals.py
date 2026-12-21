from functools import cache
from typing import Any, Generator


class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        # Top-Down DP: O(n * m * l) time, O(n * m * l)
        # space, where l is the max element length

        n = len(s1)
        m = len(s2)

        def parse_element_length(
            s: str, i: int
        ) -> Generator[tuple[int, int], Any, None]:
            length = 0
            for j in range(i, len(s)):
                if not s[j].isdigit():
                    break
                length = length * 10 + int(s[j])
                yield j + 1, length

        @cache
        def dp(i: int, j: int, diff: int) -> bool:
            if i == n and j == m:
                return diff == 0
            if diff < 0:
                if j == m:
                    return False
                if s2[j].isalpha():
                    return dp(i, j + 1, diff + 1)
                for k, element_length in parse_element_length(s2, j):
                    if dp(i, k, diff + element_length):
                        return True
                return False
            if diff > 0:
                if i == n:
                    return False
                if s1[i].isalpha():
                    return dp(i + 1, j, diff - 1)
                for k, element_length in parse_element_length(s1, i):
                    if dp(k, j, diff - element_length):
                        return True
                return False
            if i == n or j == m:
                return False
            if s1[i].isnumeric():
                for k, element_length in parse_element_length(s1, i):
                    if dp(k, j, -element_length):
                        return True
                return False
            if s2[j].isnumeric():
                for k, element_length in parse_element_length(s2, j):
                    if dp(i, k, element_length):
                        return True
                return False
            return s1[i] == s2[j] and dp(i + 1, j + 1, 0)

        return dp(0, 0, 0)
