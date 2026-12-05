from collections import Counter
def parseInput():
    f = open('day4/input.txt', 'r')    
    index = 0
    expected = []
    original = ""
    for line in f:
        original += line.strip()
        for char in line.strip():
            if char != "?":
                expected.append((index, char))
            index += 1
    expected.sort()
    return (original, expected)

# The idea is to repeat the sub string in different length until a substring that never occurs a diff at any character.
# Mistake: Try to generate string from scratch using BFS or DFS
def isRepeatableSubString(s, expected):
    candidates = [char for char in s]
    curr = s
    for i, c in expected:
        while len(curr) <= i:
            curr += s
        if c != "?" and curr[i] == "?":
            if candidates[i% len(s)] == "?":
                candidates[i%len(s)] = c
            elif candidates[i% len(s)] != c:
                return False
        elif curr[i] != "?" and curr[i] != c:
            return False
    return True

def main():
    original, expected = parseInput()
    for i in range(1, len(original)):
        r = isRepeatableSubString(original[:i], expected)
        if r:
            print("Answer:", i)
            break

main()    

# Answer 1655