class Solution:
    def minLights(self, lights: list[int]) -> int:
        # Sweep Line: O(n) time, O(n) space

        n = len(lights)
        light_boundaries = [0] * (n + 1)
        for i, v in enumerate(lights):
            if v == 0:
                continue
            light_boundaries[max(0, i - v)] += 1
            light_boundaries[min(n, i + v + 1)] -= 1
        cur_lights = 0
        min_additional_bulbs = 0
        for i in range(n):
            cur_lights += light_boundaries[i]
            if cur_lights == 0:
                light_boundaries[i] += 1
                light_boundaries[min(n, i + 3)] -= 1
                cur_lights += 1
                min_additional_bulbs += 1
        return min_additional_bulbs
