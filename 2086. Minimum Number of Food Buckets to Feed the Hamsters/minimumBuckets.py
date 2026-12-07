class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        # Greedy: O(n) time, O(n) space

        n = len(hamsters)
        if (
            "HHH" in hamsters
            or hamsters == "H"
            or hamsters.startswith("HH")
            or hamsters.endswith("HH")
        ):
            return -1
        has_food_bucket = [False] * n
        for i in range(n):
            if hamsters[i] == "H":
                if i - 1 >= 0 and has_food_bucket[i - 1]:
                    continue
                elif i + 1 < n and hamsters[i + 1] == ".":
                    has_food_bucket[i + 1] = True
                else:
                    has_food_bucket[i - 1] = True
        min_food_buckets = has_food_bucket.count(True)
        return min_food_buckets
