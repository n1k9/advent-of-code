import std/[os, strutils]
import utils
import day01, day02, day03

when isMainModule:
  if paramCount() < 3:
    echo "Usage: aoc2026 <day> <part> <input-file>"

    quit(1)

  let day  = paramStr(1)
  let part = paramStr(2)
  let path = paramStr(3)
  
  echo "Day ", day, " Part ", part, ": "
  case day
  of "1":
    let input = readInputSeq(path)
    case part
    of "1": echo "- result: ", solveDay01Part1(input)
    of "2": echo "- result: ", solveDay01Part2(input)
    else:
      echo "Unknown part for day ", day 
      quit(1)
  of "2":
    let input = readInput(path)
    case part
    of "1": echo "- result: ", solveDay02Part1(input)
    of "2": echo "- result: ", solveDay02Part2(input)
    else:
      echo "Unknown part for day ", day
      quit(1)
  of "3":
    let input = readInputSeq(path)
    case part
    of "1": echo "- result: ", solveDay03Part1(input)
    of "2": echo "- result: ", solveDay03Part2(input)
    else:
      echo "Unknown part for day ", day
      quit(1)
  else:
    echo "Unknown day: ", day
    quit(1)
