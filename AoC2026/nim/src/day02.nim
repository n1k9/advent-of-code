
import std/[strutils, sequtils, tables, algorithm]

let pattern = "roygbv"

proc solveDay02Part1*(input: string): int =
    var waypoints = pattern & pattern
    var distance = 0
    var index = 0
    for w in input:
        let dist = waypoints.find(w, start=1)
        distance += dist
        echo w, " ", dist, " - ", waypoints
        waypoints = waypoints.substr(dist) & pattern
    result = distance

proc solveDay02Part2*(input: string): int =
    let countTable = newCountTable[char](input)
    echo " - count table ", countTable
    let newProgram = 'r'.repeat(countTable['r']) &
                    'v'.repeat(countTable['v']) &
                    'b'.repeat(countTable['b']) &
                    'g'.repeat(countTable['g']) &
                    'y'.repeat(countTable['y']) &
                    'o'.repeat(countTable['o'])
    result = solveDay02Part1(newProgram)
