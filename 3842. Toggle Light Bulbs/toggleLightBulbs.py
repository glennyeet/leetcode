class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        # Simulation: O(n) time, O(1) space

        bulb_statuses = [False] * 100
        for bulb in bulbs:
            i = bulb - 1
            bulb_statuses[i] = not bulb_statuses[i]
        bulbs_on = []
        for i, bulb_on in enumerate(bulb_statuses):
            if bulb_on:
                bulbs_on.append(i + 1)
        return bulbs_on
