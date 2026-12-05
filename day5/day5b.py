from collections import defaultdict
def parseInput():
    f = open("day5/input.txt", "r")
    buttons = []
    for line in f:
        buttons = [b.strip("[]") for b in line.strip().split(" ")]
    return buttons

def press(button, nbr):
    if button.startswith("*"):
        return int(button[1:]) * nbr
    if button == "oct":
        if nbr == 0:
            return 0
        result = ""
        while nbr > 0:
            remainder = nbr % 8
            result = str(remainder) + result
            nbr = nbr // 8
        return int(result)
    if button == "bksp":
        if len(str(nbr)) == 1:
            return 0
        return int(str(nbr)[:-1])
    if button.startswith("/"):
        return nbr // int(button[1:])
    if "->" in button:
        a, b = button.split("->")
        return int(str(nbr).replace(a, b))
    return int(str(nbr) + button)

# The main thing that prevent the queue from exploding is to have a visited list with the number and the button 
def bfs(buttons):
    queue = [(b, 0) for b in buttons]
    result = set()
    visited = set()
    while queue:
        b, nbr = queue.pop()
        nextNbr = press(b, nbr)
        if nextNbr > 9999:
            continue
        result.add(nextNbr)
        for button in buttons:
            if (nextNbr, button) not in visited:
                visited.add((nextNbr, button))
                queue.append((button, nextNbr))
    return result
def main():
    buttons = parseInput()
    result = bfs(buttons)
    print(sum(result))
main()
# answer = 40426197