from collections import defaultdict


class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        # Union Find + Hash Table + Stack: O(n * log(n)) time, O(n) space

        n = len(s)
        parents = [i for i in range(n)]
        rank = [1 for _ in range(n)]

        def find(x: int) -> int:
            if parents[x] != x:
                parents[x] = find(parents[x])
            return parents[x]

        def union(a: int, b: int):
            root_a = find(a)
            root_b = find(b)
            if root_a != root_b:
                if rank[root_a] < rank[root_b]:
                    parents[root_a] = root_b
                else:
                    if rank[root_a] == rank[root_b]:
                        rank[root_a] += 1
                    parents[root_b] = root_a

        for a, b in pairs:
            union(a, b)
        chars_by_root = defaultdict(list)
        for i in range(n):
            root = find(i)
            chars_by_root[root].append(s[i])
        for chars in chars_by_root.values():
            chars.sort(reverse=True)
        smallest_string = []
        for i in range(n):
            root = find(i)
            smallest_string.append(chars_by_root[root].pop())
        smallest_string = "".join(smallest_string)
        return smallest_string
