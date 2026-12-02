from ...base import TextSolution, answer
from collections import Counter
from itertools import pairwise

class Solution(TextSolution):
    _year = 2026
    _day = 2

    distance = {
        "r": {"o": 1, "y": 2, "g": 3, "b": 4, "v": 5, "r": 6},
        "o": {"y": 1, "g": 2, "b": 3, "v": 4, "r": 5, "o": 6},
        "y": {"g": 1, "b": 2, "v": 3, "r": 4, "o": 5, "y": 6},
        "g": {"b": 1, "v": 2, "r": 3, "o": 4, "y": 5, "g": 6},
        "b": {"v": 1, "r": 2, "o": 3, "y": 4, "g": 5, "b": 6},
        "v": {"r": 1, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6},
    }

    @answer(3604)
    def part_1(self) -> int:
        start = 0 if self.input[0] == "r" else self.distance["r"][self.input[0]]
        
        return start + sum(
            self.distance[prev][curr]
            for prev, curr in pairwise(self.input)
        )

    @answer(5965)
    def part_2(self) -> int:
        # Take the colours in the order that maximises the distance
        rearranged_program = sorted(self.input, key=lambda x: self.distance["r"][x], reverse=True)
        start = self.distance["r"][rearranged_program[0]]

        return start + sum(
            self.distance[prev][curr]
            for prev, curr in pairwise(rearranged_program)
        )