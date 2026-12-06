from ...base import StrSplitSolution, answer
from collections import deque
from functools import partial
import math
import re


class Solution(StrSplitSolution):
    _year = 2026
    _day = 5

    separator = " "

    append = re.compile(r"\[(\d+)\]")
    def _append(self, val: int, curr: int) -> int:
        return curr * 10 + val

    multiply = re.compile(r"\[\*(\d+)\]")
    def _multiply(self, val: int, curr: int) -> int:
        return curr * val

    divide = re.compile(r"\[\/(\d+)\]")
    def _divide(self, val: int, curr: int) -> int:
        return math.floor(curr / val)

    replace = re.compile(r"\[(\d+)\-\>(\d+)\]")
    def _replace(self, val1: int, val2: int, curr: int) -> int:
        return int(str(curr).replace(str(val1), str(val2)))

    def _oct(self, curr: int) -> int:
        return int(oct(curr)[2:])

    def _bksp(self, curr: int) -> int:
        return curr // 10


    @answer((24342, 38080805))
    def solve(self) -> tuple[int, int]:
        actions = {}
        for action in self.input:
            if m := self.append.match(action):
                func = partial(self._append, int(m.group(1)))
            elif m := self.multiply.match(action):
                func = partial(self._multiply, int(m.group(1)))
            elif m := self.divide.match(action):
                func = partial(self._divide, int(m.group(1)))
            elif m := self.replace.match(action):
                func = partial(self._replace, int(m.group(1)), int(m.group(2)))
            elif action == "[oct]":
                func = self._oct
            elif action == "[bksp]":
                func = self._bksp

            actions[action] = func
        
        part_1, part_2 = {0}, {0}

        # Part 1: BFS with max 3 button presses
        queue_1 = deque([(0, 3)])
        while queue_1:
            curr_value, presses_left = queue_1.popleft()

            if presses_left == 0:
                part_1.add(curr_value)
            else:
                for action in self.input:
                    new_value = actions[action](curr_value)
                    queue_1.append((new_value, presses_left-1))

        # Part 2: BFS with any button presses
        queue_2 = deque([0])
        while queue_2:
            curr_value = queue_2.popleft()

            for action in self.input:
                new_value = actions[action](curr_value)
                if new_value in part_2:
                    continue
                if new_value > 9999:
                    continue
                part_2.add(new_value)
                queue_2.append(new_value)
        
        return sum(part_1), sum(part_2)