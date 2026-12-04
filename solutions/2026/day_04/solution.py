from ...base import StrSplitSolution, answer

class Solution(StrSplitSolution):
    _year = 2026
    _day = 4

    def find_shortest_sequence(self, barcode: str) -> int:
        N = len(barcode)

        for cycle_len in range(1, N):
            colours = [None] * cycle_len
            for index, curr_colour in enumerate(barcode):
                if curr_colour == '?':
                    continue

                i = index % cycle_len
                if colours[i] is None:
                    colours[i] = curr_colour
                elif colours[i] != curr_colour:
                    break
            else:
                return cycle_len
        else:
            return N

    @answer(7928)
    def part_1(self) -> int:
        return sum(
            self.find_shortest_sequence(barcode)
            for barcode in self.input
        )

    @answer(1844)
    def part_2(self) -> int:
        return self.find_shortest_sequence("".join(self.input))
