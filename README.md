# adventofcode-2026

## Day 3
**Problem:** Given a grid each cell is marked with # for tree and . for empty
- Part 1: find all the squares formed by trees.
- Part 2: find all the squares and rotated squares formed by trees.

**Solution part 1:** iterate through rows between 1 to the length of the matrix and for each cell marked with # iterate rows and cols in range of the maximum side length a square can possibly have with that cell as the bottom right of the square. If there is any left, diagonal and right cell that can form a square then count it as 1 square.
**Solution part 2:** Same here except a small change for find the rotated squares. The difficult part is to figure out how to calculate the positions of left, top, right cells based on the bottom cell position and the row and cols distance from the bottom cell to the left cell.
## Day 4
**Problem:** Given a list of strings
- Part 1: find the shortest repeatable substring for each string.
- Part 2: find the shortest reapeatble substring for all strings that put together into one long string from the list

**Solution part 1 & 2:** Solved by iterating the substring in different lengths. The substrings to check have length between 1 to the length of the original string. For each substring,  repeat the substring and check if all characters in the original string matches the string constructed by repeating the substring. To handle the missing characters (?) a candidates list is used to store characters from the substring. Whenever a character is ? in the substring but is a real character in the original string then we put that character in the candidates list. Next time if we see character in the original string in the same position but if the character is different from what we store in candidates list then we return False because it means the substring is not repeatable to match the origin string.
**Solution part 2:** 
## Day 5
**Problem:** Given a list of buttons
- Part 1: find every number that can be reached with at most three button presses.
- Part 2: find every number reachable in any order of button presses.

**Solution part 1:** Solved using BFS with prunning on the number of presses. 

**Solution part 2:** Solved using BFS as in solution one but added a visited list to avoid duplications to be added to the queue. The visited list contains elements of (number, button to press next)
