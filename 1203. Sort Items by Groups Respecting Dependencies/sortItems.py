from collections import defaultdict, deque


class Solution:
    def sortItems(
        self, n: int, m: int, group: list[int], beforeItems: list[list[int]]
    ) -> list[int]:
        # Topological Sort: O(n + b) time, O(n + b) space, where b is the
        # size of beforeItems

        is_group_used = [False] * (n + 2)
        for g in group:
            if g != -1:
                is_group_used[g] = True
        next_unused_group = 0
        group2 = group.copy()
        for i in range(n):
            if group2[i] == -1:
                while is_group_used[next_unused_group]:
                    next_unused_group += 1
                group2[i] = next_unused_group
                is_group_used[next_unused_group] = True
        group_items = defaultdict(list)
        for i, g in enumerate(group2):
            group_items[g].append(i)
        item_successors = defaultdict(set)
        group_successors = defaultdict(set)
        group_in_degrees = defaultdict(int)
        item_in_degrees = defaultdict(int)
        for i, items in enumerate(beforeItems):
            for item in items:
                if (
                    group2[i] != group2[item]
                    and group2[i] not in group_successors[group2[item]]
                ):
                    group_successors[group2[item]].add(group2[i])
                    group_in_degrees[group2[i]] += 1
                if group2[i] == group2[item]:
                    item_successors[item].add(i)
                    item_in_degrees[i] += 1
        group_queue = deque()
        for i in range(n):
            if is_group_used[i] and group_in_degrees[i] == 0:
                group_queue.append(i)
        sorted_items_list = []
        while group_queue:
            cur_group = group_queue.popleft()
            item_queue = deque()
            for item in group_items[cur_group]:
                if item_in_degrees[item] == 0:
                    item_queue.append(item)
            while item_queue:
                cur_item = item_queue.popleft()
                sorted_items_list.append(cur_item)
                for item in item_successors[cur_item]:
                    item_in_degrees[item] -= 1
                    if item_in_degrees[item] == 0:
                        item_queue.append(item)
            for g in group_successors[cur_group]:
                group_in_degrees[g] -= 1
                if group_in_degrees[g] == 0:
                    group_queue.append(g)
        if len(sorted_items_list) != n:
            return []
        return sorted_items_list
