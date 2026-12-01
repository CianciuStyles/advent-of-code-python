from ...base import IntSplitSolution, answer
from collections import Counter
from math import prod

class Solution(IntSplitSolution):
    _year = 2026
    _day = 1

    @answer(36376469)
    def part_1(self) -> int:
        counter = Counter(self.input)
        return prod(id_ for id_, _ in counter.most_common(3))

    @answer(284762202)
    def part_2(self) -> int:
        counter = Counter(self.input)
        return prod(id_ for id_, _ in counter.most_common()[-3:])