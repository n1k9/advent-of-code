# --- Day 14: Restroom Redoubt ---
#
from collections import namedtuple
import re
from utils import read_file, Point, Vector2D

Robot = namedtuple('Robot', ['p', 'v'])

tt = [
    "p=0,4 v=3,-3",
    "p=6,3 v=-1,-3",
    "p=10,3 v=-1,2",
    "p=2,0 v=2,-1",
    "p=0,0 v=1,3",
    "p=3,0 v=-2,-2",
    "p=7,6 v=-1,-3",
    "p=3,0 v=-1,-2",
    "p=9,3 v=2,3",
    "p=7,3 v=-1,2",
    "p=2,4 v=2,-3",
    "p=9,5 v=-3,-3",
]

def parser(lines: list[str]) -> list[Robot]:
    def extract(s: str) -> list:
        return re.findall(r'[-0123456789]+', s)
    datas = []
    for l in lines:
        int_list = list(map(int, extract(l)))
        datas.append(Robot(
            Point(*int_list[:2]),
            Vector2D(*int_list[2:])
        ))
    return datas

def _calc_coord(p, v, t, s):
    return (p + v * t) % s

def _print_bathroom(b: dict, size: tuple, value=None):
    for j in range(size[1]):
        for i in range(size[0]):
            if b.get(Point(i, j)):
                print(value if value else b.get(Point(i, j)), end="")
            else:
                print('.', end="")
        print()

def simulate(robots: list[Robot], space: tuple, time: int) -> dict :
    bathroom = {}
    for robot in robots:
        pos = Point(_calc_coord(robot.p.x, robot.v.x, time, space[0]),
                    _calc_coord(robot.p.y, robot.v.y, time, space[1]))
        if pos in bathroom:
            bathroom[pos] += 1
        else:
            bathroom[pos] = 1
    return bathroom

def count_quad_robots(robots_distribution: dict, space: tuple) -> tuple :
    m_row = space[0] // 2
    m_col = space[1] // 2
    pos_NO = [(Point(r, c)) for r in range(m_row) for c in range(m_col)]
    pos_NE = [(Point(r, c)) for r in range(m_row) for c in range(m_col+1, space[1]+1)]
    pos_SE = [(Point(r, c)) for r in range(m_row+1, space[0]+1) for c in range(m_col+1, space[1]+1)]
    pos_SO = [(Point(r, c)) for r in range(m_row+1, space[0]+1) for c in range(m_col)]
    return (
        list(map(lambda x: robots_distribution.get(x, 0), pos_NO)),
        list(map(lambda x: robots_distribution.get(x, 0), pos_NE)),
        list(map(lambda x: robots_distribution.get(x, 0), pos_SE)),
        list(map(lambda x: robots_distribution.get(x, 0), pos_SO)),
    )

def part1(robots: list[Robot], space: tuple, time: int) -> int:
    robots_distribution = simulate(robots, space, time)
    count_lists = count_quad_robots(robots_distribution, space=space)
    return sum(count_lists[0])*sum(count_lists[1])*sum(count_lists[2])*sum(count_lists[3])

def part2(robots: list[Robot], space: tuple, starttime: int=0) -> int:
    i = starttime
    while i < 10000:
        print("time:", i)
        disp = simulate(robots, space=space, time=i)
        _print_bathroom(disp, size=space, value="#")
        i += 1
    return i

def _tests():
    test_robots = parser(tt)
    assert test_robots[0] == Robot(p=Point(0,4), v=Vector2D(3,-3))
    assert _calc_coord(2, 2, 5, 11) == 1
    assert _calc_coord(4, -3, 5, 7) == 3
    _print_bathroom(simulate(test_robots, space=(11,7), time=100), size=(11, 7))
    assert part1(test_robots, space=(11,7), time=100) == 12

if __name__ == '__main__':
    _tests()
    datas = read_file('../datas/day14.txt')
    robots = parser(datas)

    print("Part 1:", part1(robots, space=(101,103), time=100))
    print("Part 2:", part2(robots, space=(101,103), starttime=0))
