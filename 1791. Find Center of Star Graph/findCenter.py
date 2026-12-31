class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        # Hash Table: O(1) time, O(1) space

        nodes = set()
        for u, v in edges:
            if u in nodes:
                return u
            if v in nodes:
                return v
            nodes.add(u)
            nodes.add(v)
        return -1
