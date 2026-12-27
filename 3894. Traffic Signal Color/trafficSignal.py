class Solution:
    def trafficSignal(self, timer: int) -> str:
        # Simulation: O(1) time, O(1) space

        if timer == 0:
            return "Green"
        elif timer == 30:
            return "Orange"
        elif 30 < timer <= 90:
            return "Red"
        else:
            return "Invalid"
