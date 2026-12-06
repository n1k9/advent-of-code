import std/[os, strutils]

proc readInput*(path: string): string =
  result = readFile(path).strip()

proc readInputSeq*(path: string): seq[string] =
  result = readFile(path).strip().splitLines()