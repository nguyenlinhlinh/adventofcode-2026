from collections import Counter
def parseLine(line):
    line = line.strip()
    expected = []
    index = 0
    for char in line:
        if char != "?":
            expected.append((index, char))
        index += 1
    expected.sort()
    return line, expected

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

def getShortestRepeatableSubstring(s, expected):
    for i in range(1, len(s)):
        r = isRepeatableSubString(s[:i], expected)
        if r:
            return i
    return len(s)
def main():
    f = open('day4/input.txt', 'r')
    total = 0
    for line in f:
        original, expected = parseLine(line)
        total += getShortestRepeatableSubstring(original, expected)
    print("Total number of required instructions:", total)        

main()
# Answer 7971