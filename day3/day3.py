def parseInput():
    f = open('day3/input.txt', 'r')
    rows = 0
    matrix = []
    for line in f:
        cols = 0 
        matrixRows = []
        for char in line.strip():
            if char == "#":
                matrixRows.append(True)
            else:
                matrixRows.append(False)
            cols += 1
        matrix.append(matrixRows)
        rows += 1
    return rows, cols, matrix

def nbrOfSquares(rows, cols, matrix):
    counter = 0
    for r in range(1, rows):
        for c in range(1, cols):
            if matrix[r][c] == 0:
                continue
            # The maximum side length a square can have
            maxSideLength = min(r,c)
            for i in range(1, maxSideLength + 1):
                # left cell, top cell, diagonal cell
                if matrix[r][c - i] and matrix[r-i][c] and matrix[r-i][c-i]:
                    counter += 1
    return counter

def main():
    rows, cols, matrix = parseInput()
    totalNbrOfSquares = nbrOfSquares(rows, cols, matrix)
    print("The total number of squares:", totalNbrOfSquares)

main()


    
    

        
        


