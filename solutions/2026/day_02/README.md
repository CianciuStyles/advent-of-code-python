# Day 2 (2026)

`Fulminating Farmland` ([prompt](https://adventofcode.com/2026/day/2))

## Part 1
I have hand-crafted a lookup table that, for each colour, returns how many steps are required to reach the next colour in the program, taking into account the initial movement from the `r` position. At this point, the solution is just to sum all the steps required to travel between each pair of waypoints.

## Part 2
The trick for this part is rearranging the program such that the robot would always move the furthest (i.e., sorting the program using the reverse of the distances from the `r` position as the `key`); after that, the solution becomes the same as the one for the previous part.