class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        # Hash Table + Enumeration: O(n) time, O(n) space

        possible_bulb_statuses = set()
        button_statuses = (False, True)
        for button1 in button_statuses:
            for button2 in button_statuses:
                for button3 in button_statuses:
                    for button4 in button_statuses:
                        buttons_used = button1 + button2 + button3 + button4
                        if buttons_used <= presses and presses % 2 == buttons_used % 2:
                            bulb_statuses = [False] * n
                            for i in range(n):
                                if button1:
                                    bulb_statuses[i] = not bulb_statuses[i]
                                if button2 and i % 2 == 1:
                                    bulb_statuses[i] = not bulb_statuses[i]
                                if button3 and i % 2 == 0:
                                    bulb_statuses[i] = not bulb_statuses[i]
                                if button4 and i % 3 == 0:
                                    bulb_statuses[i] = not bulb_statuses[i]
                            possible_bulb_statuses.add(tuple(bulb_statuses))
        return len(possible_bulb_statuses)
