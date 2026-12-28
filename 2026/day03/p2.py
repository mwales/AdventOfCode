#!/usr/bin/env python3

import sys

# First attempt at this had a hard time with duplicating squares (probably not
# doing a very good job of efficiently finding the squares to begin with).  So
# I made it that I could add a square to a set by basically representing the
# the square as a tuple of tuples (easily hashable / sortable)

def debug(msg):
    if False:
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

    def rotateVectorPoint90(self):
        retVal = []
        retVal.append(Point(self.x, self.y))
        retVal.append(Point(-self.y, self.x))
        retVal.append(Point(-self.x, -self.y))
        return retVal

    def __lt__(self, other):
        return (self.x,self.y) < (other.x,other.y)

    def __eq__(self, other):
        return self.x == other.x and self.y == other.y

    def __hash__(self):
        return hash( (self.x, self.y) )
         


class SquareData:
    def __init__(self, p1, p2):
        #debug(f"Forming square using points {p1} and {p2}")
        vp = Point(p2.x - p1.x, p2.y - p1.y)
        pl = p1
        vl = vp.rotateVectorPoint90()
        p3=p2.add(vl[1])
        p4=p3.add(vl[2])
        self.init_from_point_list(p1, p2, p3, p4)
        #debug(f"Formed square: {self}")

    def init_from_point_list(self, p1, p2, p3, p4):
        pl = [p1, p2, p3, p4]
        self.spl = tuple(sorted(pl))

    def __getitem__(self, index):
        if index < 0 or index >= 4:
            raise IndexError("Only 4 points in a square")
        return self.spl[index]
 
    def __repr__(self):
        tpl = []
        for p in self.spl:
            tpl.append( str(p) )
        ret_val = ",".join(tpl)
        return ret_val

    def __eq__(self, other):
        ret_val = self.spl == other.spl
        if ret_val:
            debug(f"  {self.spl} == {other.spl}")
        else:
            debug(f"  {self.spl} != {other.spl}")
        return ret_val

    def __hash__(self):
        #debug(f"Hashing: {self.spl} = {hash(self.spl)}, type={type(self.spl)}, subt={type(self.spl[0])}")
        return hash(self.spl)

       
        

class Grid:
    def __init__(self, input_lines):
        self.width = len(input_lines[0])
        self.height = len(input_lines)

        self.grid = dict()
        for y in range(self.height):
            for x in range(self.width):
                if input_lines[y][x] == '#':
                    self.grid[ (x,y) ] = input_lines[y][x]

    def getVal(self, pt):
        if pt.x < 0 or pt.x >= self.width:
            debug(f"getVal({pt}) = None")
            return None

        if pt.y < 0 or pt.y >= self.height:
            debug(f"getVal({pt}) = None")
            return None

        
        ret_val = self.grid.get( (pt.x, pt.y), '.') 
        #debug(f"getVal({pt}) = {ret_val}")
        return ret_val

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

    def getPositiveVectorPoints(self, pt):
        # Return a list of all points that would create positive x,y vector
        # points from given point
        ret_val = []
        for x in range(pt.x + 1, self.width):
            for y in range(pt.y + 1, self.height):
                other_point = pt.add(Point(x,y))
                if self.getVal(other_point) == '#':
                    ret_val.append(Point(other_point.x - pt.x, other_point.y - pt.y))

        return ret_val

    def createSquare(self, p1, p2):
        sd = SquareData(p1, p2)
        return sd

    def is_square_valid(self, sd):
        for p in sd:
            if self.getVal(p) != '#':
                debug(f"Square {sd} not valid, {p} not in grid")
                return False

        debug(f"Square {sd} is VALID")
        return True

    def isSquare(self, pt, npVec):
        debug(f"isSquare({pt},{npVec})")

        if self.getVal(pt) != '#':
            return False

        cur_point = pt
        other_points = npVec.rotateVectorPoint90()
        for op in other_points:
            debug(f"cur_point={cur_point} and op={op}")
            cur_point = cur_point.add(op)

            if self.getVal(cur_point) != '#':
                return False

        return True

    def get_point_list(self):
        ret_val = []
        for x,y in self.grid:
            debug(f"Adding point {x},{y} to the point list")
            ret_val.append( Point(x,y) )
        return ret_val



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

    pl = g.get_point_list()
    print(f"Point List: {pl}")

    set_of_squares = set()
    for p1 in pl:
        for p2 in pl:
            if p1 == p2:
                continue

            sd = SquareData(p1, p2)

            if g.is_square_valid(sd):
                debug(f"Square {sd} is valid")
                set_of_squares.add(sd)


    print("Done analysis")
    print(f"Valid Squares qty {len(set_of_squares)}")

    #for s in set_of_squares:
    #    debug(f"> sq: {s} h: {hash(s)}")

           
            


if __name__ == "__main__":
    main(sys.argv)
