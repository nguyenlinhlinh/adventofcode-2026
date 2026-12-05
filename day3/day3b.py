def parseInput():
    f = open('day3/input.txt', 'r')
    rowCol = {}
    colRow = {}
    rows = 0
    matrix = []
    for line in f:
        cols = 0 
        matrixRows = []
        for char in line.strip():
            if char == "#":
                matrixRows.append(True)
                if rows in rowCol:
                    rowCol[rows].append(cols)
                else:
                    rowCol[rows] = [cols]
                if cols in colRow:
                    colRow[cols].append(rows)
                else:
                    colRow[cols] = [rows]
            else:
                matrixRows.append(False)
            cols += 1
        matrix.append(matrixRows)
        rows += 1
    return rows, cols, matrix


def countSquares(r, c, matrix):
    counter = 0
    maxSide = min(r,c)
    for i in range(1, maxSide + 1):
        if matrix[r][c - i] and matrix[r-i][c] and matrix[r-i][c-i]:
            counter += 1
    return counter

def isInRange(value, maxValue):
    return 0 <= value < maxValue

def countRotatedSquares(r, c, matrix):
    # r, c is position of the bottom cell
    rows = len(matrix)
    cols = len(matrix[0])
    counter = 0
    # (r1, c1) is position of the left cell
    for r1 in range(1, r):
        for c1 in range(0,c):
            if matrix[r1][c1] == 0:
                continue

            colDiff = c - c1 
            rowDiff = r - r1
            # Position of the top cell
            r2, c2 = r1 - colDiff, c1 + rowDiff
            # Position of the right cell
            r3, c3 = r - colDiff, c + rowDiff

            if r2 in range(0, rows) and r3 in range(rows) and c2 in range(cols) and c3 in range(cols) and matrix[r2][c2] and matrix[r3][c3]:
                counter += 1
    return counter

def main():
    rows, cols, matrix = parseInput()
    counter = 0
    for r in range(1, rows):
        for c in range(1, cols):
            if matrix[r][c] == 0:
                continue
            counter += countSquares(r, c, matrix)
            counter += countRotatedSquares(r, c, matrix)
    print("Total numbers of squares:", counter)

main()

# Answer 1119