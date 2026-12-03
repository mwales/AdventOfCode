#!/usr/bin/env python3

import sys


def debug(msg):
    if True:
        sys.stderr.write(f"{msg}\n")

def dist_pattern(pat):
    single_path = "roygbv"
    double_path = single_path * 2
    debug(f"wrap val = {len(single_path)}")

    cur_index = 0
    cur_dist = 0

    for p in pat:
        next_pos = double_path.find(p, cur_index+1)
        nd = (next_pos - cur_index)
        cur_dist += nd
        cur_index = next_pos % len(single_path)
        debug(f"Searching for {p}, cur_index={cur_index}, next_pos={next_pos}, nd={nd}, cur_dist={cur_dist}")

    return cur_dist


def main(argv):

    if (len(argv) < 2):
        print("Usage: {} inputfile".format(sys.argv[0]))
        return

    f = open(argv[1])
    data = f.read().strip().split("\n")
    f.close()

    for pattern in data:
        sol = dist_pattern(pattern)
        print(f"Solution: {sol}")
               

if __name__ == "__main__":
    main(sys.argv)
