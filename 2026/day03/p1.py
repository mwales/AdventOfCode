#!/usr/bin/env python3

import sys


def debug(msg):
    if True:
        sys.stderr.write(f"{msg}\n")

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def add(self, otherPoint):
        retVal = Point(self.x + otherPoint.x, self.y + otherPoint.y)
        return retVal

    def __repr__(self):
        return f"({self.x},{self.y})"

class Grid:
    def __init__(self, input_lines):
        self.width = len(input_lines[0])
        self.height = len(input_lines)

        self.grid = dict()
        for y in range(self.height):
            for x in range(self.width):
                self.grid[ (x,y) ] = input_lines[y][x]

    def getVal(self, pt):
        debug(f"getVal({pt})")
        if pt.x < 0 or pt.x >= self.width:
            return None

        if pt.y < 0 or pt.y >= self.height:
            return None

        return self.grid[ (pt.x, pt.y) ]

    def setVal(self, pt, val):
        if pt.x < 0 or pt.x >= self.width:
            return

        if pt.y < 0 or pt.y >= self.height:
            return

        self.grid[ (pt.x, pt.y) ] = val



    def countNeighbors(self, pt, searchVal):
        n_list = []
        n_list.append( Point(-1,-1) )
        n_list.append( Point(-1,0) )
        n_list.append( Point(-1,1) )
        n_list.append( Point(0,-1) )
        n_list.append( Point(0,1) )
        n_list.append( Point(1,-1) )
        n_list.append( Point(1,0) )
        n_list.append( Point(1,1) )

        n_count = 0
        for otherPoint in n_list:
            otherPoint.add(pt)
            if self.getVal(otherPoint) == searchVal:
                n_count += 1

        return n_count

    def isSquare(self, pt, size):
        debug(f"isSquare({pt},{size})")
        if pt.x + size >= self.width:
            return False
        if pt.y + size >= self.height:
            return False

        if self.getVal(pt) == '.':
            return False
        if self.getVal(pt.add(Point(size, 0))) == '.':
            return False
        if self.getVal(pt.add(Point(0, size))) == '.':
            return False
        if self.getVal(pt.add(Point(size, size))) == '.':
            return False
        return True





def main(argv):

    if (len(argv) < 2):
        print("Usage: {} inputfile".format(sys.argv[0]))
        return

    f = open(argv[1])
    data = f.read().strip().split("\n")
    f.close()

    # Looks like all cases are square
    g = Grid(data)

    if g.width != g.height:
        print("Not a square")
        return

    s = g.width

    debug(f"Grid is {g.width} x {g.height}")

    num_squares = 0
    for x in range(s-1):
        for y in range(s-1):
            max_size = min(s-x, s-y)
            for try_size in range(1,max_size):
                pt = Point(x,y)
                if g.isSquare( pt,try_size):
                    debug(f"Square at {x},{y} of size {try_size}")
                    num_squares += 1

    print(f"Num Squares = {num_squares}")

if __name__ == "__main__":
    main(sys.argv)
