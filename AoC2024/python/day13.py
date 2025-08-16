# --- Day 13: Claw Contraption ---
# import utils
import re

tt = [
    'Button A: X+94, Y+34',
    'Button B: X+22, Y+67',
    'Prize: X=8400, Y=5400',
    '\n',
    'Button A: X+26, Y+66',
    'Button B: X+67, Y+21',
    'Prize: X=12748, Y=12176',
    '\n',
    'Button A: X+17, Y+86',
    'Button B: X+84, Y+37',
    'Prize: X=7870, Y=6450',
    '\n',
    'Button A: X+69, Y+23',
    'Button B: X+27, Y+71',
    'Prize: X=18641, Y=10279',
    '\n',
]
def parse_data(filedata: list[str]) -> list:
    def extract(s: str) -> list:
        return re.findall(r'[0123456789]+', s)
    data = []
    a = []
    b = []
    p = []
    for l in filedata:
        if l.startswith('Button A:'):
            a = list(map(int, extract(l)))
            # print("A", a)
        elif l.startswith('Button B:'):
            b = list(map(int, extract(l)))
            # print("B", b)
        elif l.startswith('Prize:'):
            p = list(map(int, extract(l)))
            # print(a, b, p)
            data.append((a,b,p))
    return data

def solve0(x1,x2,y1,y2,px,py):
    """
    >>> calc(94, 22, 34, 67, 8400, 5400)
    (80, 40)
    """
    # print (x1,x2,y1,y2,px,py)
    for a in range(101):
        for b in range(101):
            cx = a*x1 + b*x2
            cy = a*y1 + b*y2
            if cx == px and cy == py:
                return a, b
    return 0, 0

def solve1(x1,x2,y1,y2,cx,cy):
    """
    | cx = a*x1 + b*x2
    | cy = a*y1 + b*y2
    | a = (cx - b*x2) / x1
    | a = (cy - b*y2) / y1
    | y1 * (cx - b*x2) =  x1 * (cy - b*y2)
    | y1*cx - y1*b*x2 =  x1*cy - x1*b*y2
    | y1*cx - x1*cy = y1*b*x2 - x1*b*y2
    | b = (y1*cx - x1*cy) / (y1*x2 - x1*y2)
    """
    bn = (y1*cx - x1*cy)
    bd = (y1*x2 - x1*y2)
    if bn % bd == 0:
        b = bn // bd
        an = (cx - b*x2)
        if an % x1 == 0:
           a = an // x1
           return a, b
    return 0, 0

def solve(data: list[list], shift: int = 0) -> int:
    s = 0
    for v in data:
        a, b = solve1(v[0][0], v[1][0], v[0][1], v[1][1], v[2][0] + shift, v[2][1] + shift)
        s += a*3 + b
    return s



if __name__ == "__main__":
    # print(parse_data(tt))
    assert solve(parse_data(tt)) == 480
    data = parse_data(open('../datas/day13.txt').readlines())
    print("Part 1:", solve(data))
    print("Part 2:", solve(data, shift=10000000000000))
