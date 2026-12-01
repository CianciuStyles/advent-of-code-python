# Day 1 (2026)

`Dusty Shed` ([prompt](https://adventofcode.com/2026/day/1))

## Part 1
Use the `Counter` class of the standard library to build a (id, count) dictionary, retrieve the three most common IDs by calling `Counter#most_common(3)`, and multiply them together.

## Part 2
Use the `Counter` class of the standard library to build a (id, count) dictionary, retrieve the full list of (id, count) pairs by calling `Counter#most_common()` and slice the list to retrieve the three least common IDs (as the `Counter` class does not expose a `Counter#least_common()` method) , and multiply them together.
