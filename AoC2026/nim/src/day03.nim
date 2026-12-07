import std/[strutils, sequtils, tables, algorithm, syncio, strformat]

template printField(filed: seq[string]) =
    for row in input:
        for col in row:
            stdout.write(col)
        stdout.write("\n")

proc isSquare(field: seq[string], row: int, col: int, dimension: int, rotation: int): bool =
    #   A..C
    #   ....
    #   B..D
    let 
        br = row+dimension
        bc = col-rotation
        cr = row+rotation
        cc = col+dimension
        dr = row+dimension+rotation
        dc = col+dimension-rotation
        highDimension = high(field)
    echo fmt" -- B=({br},{bc}) C=({cr},{cc}) D=({dr},{dc})"
    if br > highDimension or bc > highDimension or
        cr > highDimension or cc > highDimension or
        dr > highDimension or dc > highDimension or
        br < 0 or bc < 0 or cr < 0 or dr < 0 or dc < 0:
        echo " --- exit dimension"
        result = false
    elif field[br][bc] == '#' and
        field[cr][cc] == '#' and
        field[dr][dc] == '#':
        result = true
    else:
        echo " --- exit not found"
        result = false

proc countSquares(field: seq[string], startRow: int, startCol: int, withRotation: bool = false): int =
    let 
        minHigh = min(high(field)-startRow, high(field[0])-startCol)
        maxHigh = max(high(field)-startRow, high(field[0])-startCol)
    echo fmt" -- ({startRow}, {startCol}) -> high {minHigh}"
    for i in 1..minHigh:
        var maxRot = 0
        if withRotation:
            maxRot = maxHigh
        for r in 0..maxRot: 
            echo fmt" - A=({startRow},{startCol}) dimension={i} rotation={r}"
            if isSquare(field, startRow, startCol, i, r):
                result += 1


proc solveDay03Part1*(input: seq[string]): int =
    let rows = high(input)
    let cols = high(input[0])
    var count = 0
    echo "- rows: ", rows, " - cols: ", cols
    printField(input)
    for r in 0..rows:
        for c in 0..cols:
            if input[r][c] == '#':
                count += countSquares(input, r, c)
    result = count

proc solveDay03Part2*(input: seq[string]): int =
    let rows = high(input)
    let cols = high(input[0])
    var count = 0
    echo "- rows: ", rows, " - cols: ", cols
    printField(input)
    for r in 0..rows:
        for c in 0..cols:
            if input[r][c] == '#':
                count += countSquares(input, r, c, true)
    result = count