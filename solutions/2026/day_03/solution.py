from ...base import StrSplitSolution, answer
from itertools import permutations

class Solution(StrSplitSolution):
    _year = 2026
    _day = 3

    @answer((398, 2076))
    def solve(self) -> tuple[int, int]:
        vertices = {
            (r, c)
            for r, row in enumerate(self.input)
            for c, cell in enumerate(row)
            if cell == "#"
        }
           
        part1, part2 = 0, 0
        for (x1, y1), (x2, y2) in permutations(vertices, 2):
            # The segment between two points is the side of a possible square, so let's
            # take their distance vector and create two more points by moving from
            # each point by the same distance but perpendicuarly with respect to the side
            # we have - if the two new points are in the vertices set, we have a square
            dx, dy = x2 - x1, y2 - y1
            if (x1 - dy, y1 + dx) in vertices and (x2 - dy, y2 + dx) in vertices:
                part2 += 1

                # If the side is parallel to the X or Y axis, let's count it also for part 1
                if dx == 0 or dy == 0:
                    part1 += 1

        # We divide by 4 because each square is counted 4 times (once for each vertex)
        return part1 // 4, part2 // 4
