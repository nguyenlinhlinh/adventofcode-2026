def parseInput():
    f = open("day5/input.txt", "r")
    line = f.readline()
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

def bfs(buttons):
    queue = [(b, 0, 1) for b in buttons]
    result = set()
    while queue:
        b, nbr, times = queue.pop()
        nextNbr = press(b, nbr)
        result.add(nextNbr)
        if times >= 3:
            continue
        for button in buttons:
            queue.append((button, nextNbr, times + 1))
    return result
def main():
    buttons = parseInput()
    result = bfs(buttons)
    print(sum(result))

main()

# answer 27409