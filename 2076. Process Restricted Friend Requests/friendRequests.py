class Solution:
    def friendRequests(
        self, n: int, restrictions: list[list[int]], requests: list[list[int]]
    ) -> list[bool]:
        # Union Find: O(r * m * α(n)) time, O(n + r) space, where m is the
        # size of restrictions

        parent = list(range(n))

        def union_find(x: int) -> int:
            if parent[x] != x:
                parent[x] = union_find(parent[x])
            return parent[x]

        r = len(requests)
        result = [False] * r
        for i, (u, v) in enumerate(requests):
            parent_u = union_find(u)
            parent_v = union_find(v)
            if parent_u == parent_v:
                result[i] = True
                continue
            can_be_friends = True
            for _, (x, y) in enumerate(restrictions):
                parent_x = union_find(x)
                parent_y = union_find(y)
                if (
                    parent_u == parent_x
                    and parent_v == parent_y
                    or parent_u == parent_y
                    and parent_v == parent_x
                ):
                    can_be_friends = False
                    break
            if can_be_friends:
                result[i] = True
                parent[parent_u] = parent[parent_v]
        return result
