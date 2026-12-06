import std/[os, strutils]
import day01


proc readInput(path: string): seq[string] =
  result = readFile(path).strip().splitLines()

when isMainModule:
  if paramCount() < 3:
    echo "Usage: aoc2026 <day> <part> <input-file>"

    quit(1)

  let day  = paramStr(1)
  let part = paramStr(2)
  let path = paramStr(3)
  let input = readInput(path)

  echo "Day ", day, " Part ", part, ": "
  case day
  of "1":
    case part
    of "1": echo solveDay01Part1(input)
    of "2": echo solveDay01Part2(input)
    else:
      echo "Unknown part for day 1"
      quit(1)
  else:
    echo "Unknown day: ", day
    quit(1)
