# adventofcode-2026

## Day 5
**Problem:** Given a list of buttons
- Part 1: find every number that can be reached with at most three button presses.
- Part 2: find every number reachable in any order of button presses.

**Solution part 1:** Solved using BFS with prunning on the number of presses. 

**Solution part 2:** Solved using BFS as in solution one but added a visited list to avoid duplications to be added to the queue. The visited list contains elements of (number, button to press next)