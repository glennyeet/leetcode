from collections import defaultdict


class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        # Hash Table + Enumeration: O(n * m) time, O(n * m) space

        n = len(s)
        m = len(sub)
        mappings_dict = defaultdict(set)
        for old, new in mappings:
            mappings_dict[old].add(new)
        for i in range(n - m + 1):
            for j in range(m):
                if s[i + j] != sub[j] and s[i + j] not in mappings_dict[sub[j]]:
                    break
            else:
                return True
        return False
