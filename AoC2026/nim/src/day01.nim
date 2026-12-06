import std/[strutils, sequtils, tables, algorithm]

type
  NumberCount = object
    number: string
    count: int

proc solveDay01Part1*(input: seq[string]): int =
  let table = newCountTable[string](input)
  var max: array[0..2, NumberCount]
  for k, v in table.pairs:
    echo k, ' ',  v
    if v > max[0].count:
      max[2] = max[1]
      max[1] = max[0]
      max[0] = NumberCount(number: k, count: v)
    elif v > max[1].count:
      max[2] = max[1]
      max[1] = NumberCount(number: k, count: v)
    elif v > max[2].count:
      max[2] = NumberCount(number: k, count: v)
  echo max[0].number, ' ', max[1].number, ' ', max[2].number
  result = max[0].number.parseInt() * max[1].number.parseInt() * max[2].number.parseInt()

proc solveDay01Part2*(input: seq[string]): int =
  let table = newCountTable[string](input)
  var orderedSeq = toSeq(table.pairs).sortedByIt((it[1], it[0]))
  echo orderedSeq[0][0], ' ', orderedSeq[1][0], ' ', orderedSeq[2][0]
  result = orderedSeq[0][0].parseInt() * orderedSeq[1][0].parseInt() * orderedSeq[2][0].parseInt()

